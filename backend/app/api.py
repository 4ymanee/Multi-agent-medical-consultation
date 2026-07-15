from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uuid
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '..', '..', '.env'))

from langgraph.types import Command
from app.graph import graph
from app.state import MedicalState

app = FastAPI(title="Medical Multi-Agent System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SessionResponse(BaseModel):
    thread_id: str

class StartConsultationRequest(BaseModel):
    thread_id: str
    patient_case: str
    patient_info: dict = {}

class ResumeConsultationRequest(BaseModel):
    thread_id: str
    patient_answer: Optional[str] = None
    physician_treatment: Optional[str] = None

class ConsultationStateResponse(BaseModel):
    thread_id: str
    next: str
    question_count: int
    patient_answers: list[str]
    current_question: Optional[str] = None
    diagnostic_summary: Optional[str] = None
    interim_care: Optional[str] = None
    physician_treatment: Optional[str] = None
    final_report: Optional[str] = None

class ReportResponse(BaseModel):
    final_report: str

@app.post("/sessions/start", response_model=SessionResponse)
async def start_session():
    thread_id = str(uuid.uuid4())
    return SessionResponse(thread_id=thread_id)

@app.post("/consultation/start")
async def start_consultation(request: StartConsultationRequest):
    config = {"configurable": {"thread_id": request.thread_id}}
    state_input: MedicalState = {
        "patient_case": request.patient_case,
        "patient_info": request.patient_info,
        "question_count": 0,
        "patient_answers": []
    }
    
    try:
        # On exécute le graphe jusqu'à une question en attente ou arrêt
        async for event in graph.astream(state_input, config):
            state = graph.get_state(config)
            values = state.values
            question_count = values.get("question_count", 0)
            answers = values.get("patient_answers", [])
            if question_count > len(answers):
                break
        
        state = graph.get_state(config)
        return _format_state_response(request.thread_id, state)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/consultation/resume")
async def resume_consultation(request: ResumeConsultationRequest):
    config = {"configurable": {"thread_id": request.thread_id}}
    state = graph.get_state(config)
    
    if not state:
        raise HTTPException(status_code=404, detail="Thread non trouvé")
        
    next_node = state.next[0] if state.next else None
    
    try:
        if next_node == "physician_review" and request.physician_treatment:
            # Reprise depuis l'interruption du médecin
            async for event in graph.astream(
                Command(resume={"treatment": request.physician_treatment}),
                config
            ):
                state = graph.get_state(config)
                values = state.values
                question_count = values.get("question_count", 0)
                answers = values.get("patient_answers", [])
                if question_count > len(answers):
                    break
                
        elif request.patient_answer:
            # Le patient répond à une question de l'agent
            # On met à jour l'état directement et on relance le graphe
            current_state = state.values
            answers = current_state.get("patient_answers", [])
            answers.append(request.patient_answer)
            
            # Reprise standard
            async for event in graph.astream(
                {"patient_answers": answers},
                config
            ):
                state = graph.get_state(config)
                values = state.values
                question_count = values.get("question_count", 0)
                answers = values.get("patient_answers", [])
                if question_count > len(answers):
                    break
                
        state = graph.get_state(config)
        return _format_state_response(request.thread_id, state)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/consultation/{thread_id}", response_model=ConsultationStateResponse)
async def get_consultation(thread_id: str):
    config = {"configurable": {"thread_id": thread_id}}
    state = graph.get_state(config)
    
    if not state.values:
        raise HTTPException(status_code=404, detail="Thread non trouvé")
        
    return _format_state_response(thread_id, state)

@app.get("/consultation/{thread_id}/report", response_model=ReportResponse)
async def get_report(thread_id: str):
    config = {"configurable": {"thread_id": thread_id}}
    state = graph.get_state(config)
    
    if not state.values or "final_report" not in state.values:
        raise HTTPException(status_code=404, detail="Rapport non généré")
        
    return ReportResponse(final_report=state.values["final_report"])

def _format_state_response(thread_id: str, state) -> ConsultationStateResponse:
    values = state.values
    next_action = "FINISH"
    if state.next:
        next_action = state.next[0]
        
    # Extraire la dernière question posée par l'agent depuis les messages
    current_question = values.get("current_question")
    if "messages" in values:
        messages = values["messages"]
        for msg in reversed(messages):
            if msg.type == "ai" and msg.tool_calls:
                for tc in msg.tool_calls:
                    if tc["name"] == "ask_patient":
                        if not current_question:
                            current_question = "L'agent a pose une question."
            elif msg.type == "tool" and "Question" in str(msg.content):
                if not current_question:
                    current_question = "Veuillez repondre a la question precedente."
                
    
    return ConsultationStateResponse(
        thread_id=thread_id,
        next=next_action,
        question_count=values.get("question_count", 0),
        patient_answers=values.get("patient_answers", []),
        current_question=current_question,
        diagnostic_summary=values.get("diagnostic_summary"),
        interim_care=values.get("interim_care"),
        physician_treatment=values.get("physician_treatment"),
        final_report=values.get("final_report")
    )
