from typing import List, Literal, Optional
from pydantic import BaseModel, Field, conint

Score0to100 = conint(ge=0, le=100)

class EvidenceItem(BaseModel):
    quote: str = Field(..., min_length=1, max_length=800)
    location_hint: str = Field(..., min_length=1, max_length=120)

class IssueItem(BaseModel):
    severity: Literal["low", "med", "high"]
    message: str = Field(..., min_length=1, max_length=300)
    evidence: List[EvidenceItem] = Field(default_factory=list, max_length=6)

class RecommendationItem(BaseModel):
    priority: conint(ge=1, le=5)
    title: str = Field(..., min_length=1, max_length=120)
    steps: List[str] = Field(..., min_length=1, max_length=10)

class SectionHit(BaseModel):
    score: Score0to100
    found: bool
    summary: str = Field(..., min_length=1, max_length=800)
    expected_range_minutes: str = Field(..., min_length=1, max_length=80)
    detected_location_minutes: Optional[str] = Field(default=None, max_length=80)
    evidence: List[EvidenceItem] = Field(default_factory=list, max_length=8)
    alerts: List[str] = Field(default_factory=list, max_length=8)

class StructureBlock(BaseModel):
    act1: SectionHit
    plot_point_1: SectionHit
    act2: SectionHit
    midpoint: SectionHit
    plot_point_2: SectionHit
    act3: SectionHit

class SydFieldResult(BaseModel):
    overall_score: Score0to100
    assumptions: List[str] = Field(default_factory=list, max_length=12)
    structure: StructureBlock
    issues: List[IssueItem] = Field(default_factory=list, max_length=25)
    recommendations: List[RecommendationItem] = Field(default_factory=list, max_length=15)

class AnalyzeResponse(BaseModel):
    analysis_id: str
    result: SydFieldResult

class AnalysisListItem(BaseModel):
    analysis_id: str
    created_at: str
    filename: Optional[str]
    language: str
    module: str
    overall_score: int

class AnalysisDetail(BaseModel):
    analysis_id: str
    created_at: str
    filename: Optional[str]
    language: str
    module: str
    overall_score: int
    result: SydFieldResult
