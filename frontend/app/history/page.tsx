"use client";

import { useEffect, useState } from "react";
import { listAnalyses } from "@/lib/api";
import { AnalysisListItem } from "@/lib/types";

export default function HistoryPage() {
  const [items, setItems] = useState<AnalysisListItem[]>([]);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    listAnalyses()
      .then(setItems)
      .catch((e) => setErr(e.message || "Failed"));
  }, []);

  return (
    <div className="container">
      <div className="row" style={{ justifyContent: "space-between", alignItems: "center" }}>
        <h1 style={{ margin: 0 }}>Historial</h1>
        <a className="badge" href="/">Nuevo análisis</a>
      </div>

      {err && <div className="card" style={{ marginTop: 12, borderColor: "#6b2c2c" }}>{err}</div>}

      <div className="card" style={{ marginTop: 16 }}>
        {items.length === 0 ? (
          <small>No hay análisis aún.</small>
        ) : (
          <div style={{ display: "grid", gap: 10 }}>
            {items.map((it) => (
              <a key={it.analysis_id} className="card" href={`/report/${it.analysis_id}`}>
                <div className="row" style={{ justifyContent: "space-between" }}>
                  <b>{it.filename || it.analysis_id}</b>
                  <span className="badge">{it.overall_score}</span>
                </div>
                <small>
                  {new Date(it.created_at).toLocaleString()} · {it.language.toUpperCase()} · {it.module}
                </small>
              </a>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
