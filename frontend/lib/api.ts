import { AnalysisDetail, AnalysisListItem } from "./types";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000";

export async function analyzeScript(params: {
  language: "es" | "en";
  consent_store_excerpt: boolean;
  text?: string;
  file?: File | null;
}) {
  const form = new FormData();
  form.append("language", params.language);
  form.append("consent_store_excerpt", String(params.consent_store_excerpt));
  if (params.text) form.append("text", params.text);
  if (params.file) form.append("file", params.file);

  const res = await fetch(`${API_BASE}/api/analyze`, { method: "POST", body: form });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || "Analyze failed");
  }
  return res.json() as Promise<{ analysis_id: string }>;
}

export async function listAnalyses(): Promise<AnalysisListItem[]> {
  const res = await fetch(`${API_BASE}/api/analyses`, { cache: "no-store" });
  if (!res.ok) throw new Error("Failed to load history");
  return res.json();
}

export async function getAnalysis(id: string): Promise<AnalysisDetail> {
  const res = await fetch(`${API_BASE}/api/analyses/${id}`, { cache: "no-store" });
  if (!res.ok) throw new Error("Failed to load report");
  return res.json();
}

export function downloadJsonUrl(id: string) {
  return `${API_BASE}/api/analyses/${id}/json`;
}

export function downloadPdfUrl(id: string) {
  return `${API_BASE}/api/analyses/${id}/pdf`;
}
