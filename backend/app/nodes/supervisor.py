from app.state import MedicalState
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
import logging

logger = logging.getLogger(__name__)

async def supervisor_node(state: MedicalState) -> dict:
    """
    Nœud superviseur qui route le flux selon l'état actuel.
    """
    try:
        question_count = state.get("question_count", 0)
        diagnostic_summary = state.get("diagnostic_summary", "")
        physician_treatment = state.get("physician_treatment", "")
        final_report = state.get("final_report", "")
        
        if final_report:
            return {"next": "FINISH"}
        
        if physician_treatment and not final_report:
            return {"next": "report_agent"}
            
        if diagnostic_summary and not physician_treatment:
            # Require at least one answer before physician review
            patient_answers = state.get("patient_answers", [])
            if question_count > 0 and len(patient_answers) > 0:
                return {"next": "physician_review"}
            return {"next": "diagnostic_agent"}
            
        if question_count < 5 and not diagnostic_summary:
            
            llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.0)
            sys_msg = SystemMessage(content=f"Nous en sommes à {question_count} questions posées. Faut-il continuer à interroger le patient ? Réponds OUI ou NON.")
            resp = await llm.ainvoke([sys_msg])
            if "NON" in resp.content.upper() and question_count > 0:
                pass
            
            return {"next": "diagnostic_agent"}
            
        return {"next": "diagnostic_agent"} # Fallback
    except Exception as e:
        logger.error(f"Erreur dans supervisor_node: {str(e)}")
        raise
