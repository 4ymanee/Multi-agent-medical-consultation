export interface ConsultationState {
  thread_id: string;
  next: "diagnostic_agent" | "physician_review" | "report_agent" | "FINISH";
  question_count: number;
  patient_answers: string[];
  current_question?: string;
  diagnostic_summary?: string;
  interim_care?: string;
  physician_treatment?: string;
  final_report?: string;
}

const API_BASE = "http://localhost:8000";

export const startSession = async (): Promise<{thread_id: string}> => {
  const res = await fetch(`${API_BASE}/sessions/start`, { method: "POST" });
  if (!res.ok) throw new Error("Failed to start session");
  return res.json();
};

export const startConsultation = async (thread_id: string, patient_case: string, patient_info: any = {}): Promise<ConsultationState> => {
  const res = await fetch(`${API_BASE}/consultation/start`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ thread_id, patient_case, patient_info }),
  });
  if (!res.ok) throw new Error("Failed to start consultation");
  return res.json();
};

export const resumeWithAnswer = async (thread_id: string, patient_answer: string): Promise<ConsultationState> => {
  const res = await fetch(`${API_BASE}/consultation/resume`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ thread_id, patient_answer }),
  });
  if (!res.ok) throw new Error("Failed to resume consultation");
  return res.json();
};

export const resumeWithTreatment = async (thread_id: string, physician_treatment: string): Promise<ConsultationState> => {
  const res = await fetch(`${API_BASE}/consultation/resume`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ thread_id, physician_treatment }),
  });
  if (!res.ok) throw new Error("Failed to submit treatment");
  return res.json();
};

export const getState = async (thread_id: string): Promise<ConsultationState> => {
  const res = await fetch(`${API_BASE}/consultation/${thread_id}`);
  if (!res.ok) throw new Error("Failed to get state");
  return res.json();
};

export const getReport = async (thread_id: string): Promise<{final_report: string}> => {
  const res = await fetch(`${API_BASE}/consultation/${thread_id}/report`);
  if (!res.ok) throw new Error("Failed to get report");
  return res.json();
};
