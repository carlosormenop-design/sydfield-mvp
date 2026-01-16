"use client";

import { useState } from "react";
import { analyzeScript } from "@/lib/api";

export default function HomePage() {
  const [language, setLanguage] = useState<"es" | "en">("es");
  const [text, setText] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [consent, setConsent] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function onAnalyze() {
    setError(null);
    setLoading(true);
    try {
      const resp = await analyzeScript({
        language,
        consent_store_excerpt: consent,
        text: text.trim() ? text : undefined,
        file,
      });
      window.location.href = `/report/${resp.analysis_id}`;
    } catch (e: any) {
      setError(e.message || "Error");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="container">
      <div className="row" style={{ justifyContent: "space-between", alignItems: "center" }}>
        <h1 style={{ margin: 0 }}>Syd Field Script Analyzer (MVP)</h1>
        <a className="badge" href="/history">Historial</a>
      </div>

      <div className="card" style={{ marginTop: 16 }}>
        <div className="row">
          <div style={{ flex: 1, minWidth: 220 }}>
            <label>Idioma</label>
            <select className="input" value={language} onChange={(e) => setLanguage(e.target.value as any)}>
              <option value="es">Español</option>
              <option value="en">English</option>
            </select>
          </div>

          <div style={{ flex: 2, minWidth: 280 }}>
            <label>Subir archivo (.txt / .pdf)</label>
            <input
              className="input"
              type="file"
              accept=".txt,.pdf"
              onChange={(e) => setFile(e.target.files?.[0] || null)}
            />
            <small>Si subes archivo, puede ir vacío el texto pegado.</small>
          </div>
        </div>

        <div className="hr" />

        <label>Pegar texto</label>
        <textarea
          className="input"
          rows={14}
          placeholder="Pega aquí el guion o tratamiento..."
          value={text}
          onChange={(e) => setText(e.target.value)}
        />

        <div className="row" style={{ alignItems: "center", marginTop: 12 }}>
          <label style={{ display: "flex", gap: 8, alignItems: "center" }}>
            <input type="checkbox" checked={consent} onChange={(e) => setConsent(e.target.checked)} />
            Autorizar guardar un extracto corto (máx ~1200 caracteres) para contexto en UI
          </label>
        </div>

        {error && (
          <div className="card" style={{ marginTop: 12, borderColor: "#6b2c2c" }}>
            <b>Error:</b> {error}
          </div>
        )}

        <div className="row" style={{ marginTop: 14 }}>
          <button className="btn" onClick={onAnalyze} disabled={loading}>
            {loading ? "Analizando..." : "Analizar"}
          </button>
          <a className="btn secondary" href="/history">Ver historial</a>
        </div>
      </div>
    </div>
  );
}
