import os
import json
from typing import Optional
from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
from sqlalchemy.orm import Session
from dotenv import load_dotenv

load_dotenv()

from .db import engine, Base, get_db
from .models import Analysis
from .schemas import AnalyzeResponse, AnalysisListItem, AnalysisDetail, SydFieldResult
from .rate_limit import limiter
from .modules.registry import registry
from .utils.text_extract import normalize_text, safe_truncate
from .utils.text_stats import compute_stats, sha256_hex
from .utils.json_guard import validate_model_json
from .pdf_report import build_pdf_report
from .ai.stub_service import StubAIService
from .ai.openai_service import OpenAIService

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Syd Field Analyzer MVP", version="0.1.0")

CORS_ALLOW_ORIGINS = os.getenv("CORS_ALLOW_ORIGINS", "http://localhost:3000").split(",")
CORS_ALLOW_ORIGINS = [o.strip() for o in CORS_ALLOW_ORIGINS if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ALLOW_ORIGINS if CORS_ALLOW_ORIGINS else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MAX_FILE_MB = int(os.getenv("MAX_FILE_MB", "5"))
AI_PROVIDER = os.getenv("AI_PROVIDER", "stub").lower()

def get_ai_service():
    if AI_PROVIDER == "openai":
        return OpenAIService()
    return StubAIService()

@app.middleware("http")
async def rate_limit_mw(request: Request, call_next):
    ip = request.client.host if request.client else "unknown"
    key = f"{ip}:{request.url.path}"
    if request.url.path.startswith("/api/"):
        if not limiter.allow(key):
            return JSONResponse({"detail": "Rate limit exceeded"}, status_code=429)
    return await call_next(request)

@app.post("/api/analyze", response_model=AnalyzeResponse)
async def analyze(
    request: Request,
    language: str = Form("es"),
    consent_store_excerpt: bool = Form(False),
    text: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
):
    if not text and not file:
        raise HTTPException(status_code=400, detail="Provide text or file.")

    filename = file.filename if file else None

    extracted = ""
    if file:
        content = await file.read()
        if len(content) > MAX_FILE_MB * 1024 * 1024:
            raise HTTPException(status_code=413, detail=f"File too large. Max {MAX_FILE_MB}MB.")
        if (file.filename or "").lower().endswith(".pdf"):
            from io import BytesIO
            from pypdf import PdfReader
            reader = PdfReader(BytesIO(content))
            parts = []
            for p in reader.pages:
                parts.append(p.extract_text() or "")
            extracted = "\n".join(parts)
        else:
            extracted = content.decode("utf-8", errors="ignore")
    else:
        extracted = text or ""

    extracted = normalize_text(extracted)
    if len(extracted) < 50:
        raise HTTPException(status_code=400, detail="Text too short to analyze.")

    stats = compute_stats(extracted)
    stats_dict = {
        "words": stats.words,
        "estimated_pages": stats.estimated_pages,
        "estimated_minutes": stats.estimated_minutes,
        "assumption_note": stats.assumption_note,
    }

    module = registry.get("syd_field")
    system_prompt, user_prompt = module.build_prompts(language, extracted, stats_dict)

    script_hash = sha256_hex(extracted)
    excerpt = safe_truncate(extracted, 1200) if consent_store_excerpt else None

    ai = get_ai_service()

    last_err = None
    raw = ""
    for attempt in range(1, 4):
        try:
            sys_p = system_prompt
            usr_p = user_prompt
            if attempt >= 2:
                sys_p += "\n\nSTRICT MODE: Output ONLY valid JSON object. NO prose. NO markdown. NO extra keys."
            if attempt == 3:
                sys_p += "\n\nIf uncertain, output found=false for missing sections and keep JSON valid."

            raw = await ai.complete(sys_p, usr_p)
            obj, normalized_json = validate_model_json(raw, SydFieldResult)
            result = obj

            row = Analysis(
                filename=filename,
                language=language,
                module="syd_field",
                overall_score=result.overall_score,
                result_json=normalized_json,
                consent_store_excerpt=consent_store_excerpt,
                script_hash=script_hash,
                script_excerpt=excerpt,
            )
            db.add(row)
            db.commit()
            db.refresh(row)

            return AnalyzeResponse(analysis_id=row.id, result=result)

        except Exception as e:
            last_err = str(e)

    raise HTTPException(status_code=502, detail=f"Model output invalid after retries: {last_err}")

@app.get("/api/analyses", response_model=list[AnalysisListItem])
def list_analyses(db: Session = Depends(get_db)):
    rows = db.query(Analysis).order_by(Analysis.created_at.desc()).limit(50).all()
    out = []
    for r in rows:
        out.append(AnalysisListItem(
            analysis_id=r.id,
            created_at=r.created_at.isoformat(),
            filename=r.filename,
            language=r.language,
            module=r.module,
            overall_score=r.overall_score,
        ))
    return out

@app.get("/api/analyses/{analysis_id}", response_model=AnalysisDetail)
def get_analysis(analysis_id: str, db: Session = Depends(get_db)):
    r = db.query(Analysis).filter(Analysis.id == analysis_id).first()
    if not r:
        raise HTTPException(status_code=404, detail="Not found")
    data = json.loads(r.result_json)
    result = SydFieldResult.model_validate(data)
    return AnalysisDetail(
        analysis_id=r.id,
        created_at=r.created_at.isoformat(),
        filename=r.filename,
        language=r.language,
        module=r.module,
        overall_score=r.overall_score,
        result=result,
    )

@app.get("/api/analyses/{analysis_id}/json")
def download_json(analysis_id: str, db: Session = Depends(get_db)):
    r = db.query(Analysis).filter(Analysis.id == analysis_id).first()
    if not r:
        raise HTTPException(status_code=404, detail="Not found")
    return Response(
        content=r.result_json,
        media_type="application/json",
        headers={"Content-Disposition": f'attachment; filename="{analysis_id}.json"'}
    )

@app.get("/api/analyses/{analysis_id}/pdf")
def download_pdf(analysis_id: str, db: Session = Depends(get_db)):
    r = db.query(Analysis).filter(Analysis.id == analysis_id).first()
    if not r:
        raise HTTPException(status_code=404, detail="Not found")
    result_dict = json.loads(r.result_json)
    title = f"Syd Field Report - {r.filename or analysis_id}"
    pdf_bytes = build_pdf_report(title, result_dict)
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{analysis_id}.pdf"'}
    )
