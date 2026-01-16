"use client";

import { useEffect, useMemo, useState } from "react";
import { downloadJsonUrl, downloadPdfUrl, getAnalysis } from "@/lib/api";
import { AnalysisDetail, SectionHit } from "@/lib/types";

function labelForKey(k: string) {
  const map: Record<string, string> = {
    act1: "Acto I (Setup)",
    plot_point_1: "Plot Point 1",
    act2: "Acto II (Confrontación)",
    midpoint: "Midpoint",
    plot_point_2: "Plot Point 2",
    act3: "Acto III (Clímax/Resolución)",
  };
  return map[k] || k;
}

export default function ReportPage({ params }: { params: { id: string } }) {
  const id = params.id;
  const [data, setData] = useState<AnalysisDetail | null>(null);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    getAnalysis(id)
      .then(setData)
      .catch((e) => setErr(e.message || "Failed"));
  }, [id]);

  const timeline = useMemo(() => {
    if (!data) return [];
    const s = data.result.structure as any;
    return Object.keys(s).map((k) => ({ key: k, sec: s[k] as SectionHit }));
  }, [data]);

  if (err) {
    return (
      <div className="container">
        <a className="badge" href="/">← Nuevo análisis</a>
        <div className="card" style={{ marginTop: 16, borderColor: "#6b2c2c" }}>{err}</div>
      </div>
    );
  }

  if (!data) return <div className="container"><small>Cargando...</small></div>;

  const result = data.result;

  return (
    <div className="container">
      <div className="row" style={{ justifyContent: "space-between", alignItems: "center" }}>
        <div>
          <a className="badge" href="/history">← Historial</a>
          <h1 style={{ margin: "10px 0 0 0" }}>{data.filename || data.analysis_id}</h1>
          <small>{new Date(data.created_at).toLocaleString()} · {data.language.toUpperCase()}</small>
        </div>

        <div className="row">
          <a className="btn secondary" href={downloadJsonUrl(id)}>Descargar JSON</a>
          <a className="btn" href={downloadPdfUrl(id)}>Exportar PDF</a>
        </div>
      </div>

      <div className="grid" style={{ marginTop: 16 }}>
        <div className="card">
          <div className="badge">Score general</div>
          <div className="kpi">{result.overall_score}</div>
          <div className="hr" />
          <b>Supuestos</b>
          <ul>
            {result.assumptions?.slice(0, 8).map((a, i) => <li key={i}><small>{a}</small></li>)}
          </ul>
        </div>

        <div className="card">
          <div className="badge">Timeline (hitos)</div>
          <div className="hr" />
          <div style={{ display: "grid", gap: 10 }}>
            {timeline.map(({ key, sec }) => (
              <div key={key} className="card" style={{ padding: 12 }}>
                <div className="row" style={{ justifyContent: "space-between", alignItems: "center" }}>
                  <b>{labelForKey(key)}</b>
                  <span className="badge">{sec.score} · {sec.found ? "detectado" : "no encontrado"}</span>
                </div>
                <small>Esperado: {sec.expected_range_minutes} · Detectado: {sec.detected_location_minutes || "—"}</small>
                {sec.alerts?.length > 0 && (
                  <div style={{ marginTop: 8 }}>
                    {sec.alerts.slice(0, 3).map((al, i) => (
                      <div key={i}><small>⚠ {al}</small></div>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      </div>

      <div className="grid" style={{ marginTop: 16 }}>
        <div className="card">
          <div className="badge">Evidencia</div>
          <div className="hr" />
          {timeline.map(({ key, sec }) => (
            <div key={key} style={{ marginBottom: 12 }}>
              <b>{labelForKey(key)}</b>
              <div style={{ marginTop: 6, display: "grid", gap: 8 }}>
                {sec.evidence?.length ? sec.evidence.slice(0, 4).map((ev, i) => (
                  <div key={i} className="card" style={{ padding: 10 }}>
                    <div className="row" style={{ justifyContent: "space-between" }}>
                      <small className="badge">{ev.location_hint}</small>
                    </div>
                    <div className="mono" style={{ marginTop: 6, fontSize: 12, whiteSpace: "pre-wrap" }}>
                      {ev.quote}
                    </div>
                  </div>
                )) : <small>—</small>}
              </div>
            </div>
          ))}
        </div>

        <div className="card">
          <div className="badge">Issues & Recomendaciones</div>
          <div className="hr" />

          <b>Issues</b>
          <div style={{ display: "grid", gap: 10, marginTop: 8 }}>
            {result.issues?.length ? result.issues.slice(0, 10).map((it, i) => (
              <div key={i} className="card" style={{ padding: 12 }}>
                <div className="row" style={{ justifyContent: "space-between" }}>
                  <b>{it.message}</b>
                  <span className="badge">{it.severity}</span>
                </div>
                {it.evidence?.length > 0 && (
                  <small>Con evidencia ({it.evidence.length}).</small>
                )}
              </div>
            )) : <small>—</small>}
          </div>

          <div className="hr" />

          <b>Recomendaciones</b>
          <div style={{ display: "grid", gap: 10, marginTop: 8 }}>
            {result.recommendations?.length ? result.recommendations.slice(0, 10).map((r, i) => (
              <div key={i} className="card" style={{ padding: 12 }}>
                <div className="row" style={{ justifyContent: "space-between" }}>
                  <b>{r.title}</b>
                  <span className="badge">P{r.priority}</span>
                </div>
                <ol style={{ marginTop: 8 }}>
                  {r.steps.slice(0, 6).map((s, j) => <li key={j}><small>{s}</small></li>)}
                </ol>
              </div>
            )) : <small>—</small>}
          </div>
        </div>
      </div>
    </div>
  );
}
