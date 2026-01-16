export type Severity = "low" | "med" | "high";
export type EvidenceItem = { quote: string; location_hint: string };

export type SectionHit = {
  score: number;
  found: boolean;
  summary: string;
  expected_range_minutes: string;
  detected_location_minutes?: string | null;
  evidence: EvidenceItem[];
  alerts: string[];
};

export type SydFieldResult = {
  overall_score: number;
  assumptions: string[];
  structure: {
    act1: SectionHit;
    plot_point_1: SectionHit;
    act2: SectionHit;
    midpoint: SectionHit;
    plot_point_2: SectionHit;
    act3: SectionHit;
  };
  issues: { severity: Severity; message: string; evidence: EvidenceItem[] }[];
  recommendations: { priority: number; title: string; steps: string[] }[];
};

export type AnalysisListItem = {
  analysis_id: string;
  created_at: string;
  filename?: string | null;
  language: string;
  module: string;
  overall_score: number;
};

export type AnalysisDetail = {
  analysis_id: string;
  created_at: string;
  filename?: string | null;
  language: string;
  module: string;
  overall_score: number;
  result: SydFieldResult;
};
