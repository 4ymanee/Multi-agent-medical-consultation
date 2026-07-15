from langgraph.types import interrupt
from app.state import MedicalState
import logging

logger = logging.getLogger(__name__)

def physician_review_node(state: MedicalState) -> dict:
    """
    Nœud de la revue du médecin (Human-in-the-Loop).
    Interrompt le graphe pour demander l'avis du médecin traitant.
    """
    try:
        physician_input = interrupt({
            "diagnostic_summary": state.get("diagnostic_summary"),
            "interim_care": state.get("interim_care"),
            "patient_answers": state.get("patient_answers", []),
            "message": "En attente de la revue du médecin traitant."
        })
        
        treatment = physician_input.get("treatment", "Pas de traitement spécifié.")
        return {"physician_treatment": treatment}
    except Exception as e:
        logger.error(f"Erreur dans physician_review_node: {str(e)}")
        raise
