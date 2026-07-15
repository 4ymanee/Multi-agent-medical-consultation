from typing import Annotated, Optional
from typing_extensions import TypedDict, Literal
from langgraph.graph.message import add_messages

class MedicalState(TypedDict, total=False):
    messages: Annotated[list, add_messages]
    next: Literal["diagnostic_agent", "physician_review", "report_agent", "FINISH"]
    question_count: int           # nombre de questions posées (max 5)
    patient_answers: list[str]    # réponses successives du patient
    current_question: str         # question en attente pour le patient
    interim_care: str             # recommandation intermédiaire
    diagnostic_summary: str       # synthèse clinique préliminaire
    physician_treatment: str      # traitement ou conduite à tenir du médecin
    final_report: str             # rapport final structuré
    thread_id: str                # identifiant de session
    patient_case: str             # description initiale du cas patient
    patient_info: dict            # informations du patient
