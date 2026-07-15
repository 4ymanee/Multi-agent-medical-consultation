from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, ToolMessage
from app.state import MedicalState
from app.tools.patient_tools import ask_patient
from app.tools.care_tools import recommend_interim_care
from app.tools.mcp_client import search_symptoms_db
import logging

logger = logging.getLogger(__name__)

async def diagnostic_agent_node(state: MedicalState) -> dict:
    """
    Nœud de l'agent de diagnostic.
    Pose des questions au patient jusqu'à 5 fois, puis recommande des soins intermédiaires et génère une synthèse.
    """
    try:
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
        tools = [ask_patient, recommend_interim_care, search_symptoms_db]
        llm_with_tools = llm.bind_tools(tools)
        
        question_count = state.get("question_count", 0)
        patient_case = state.get("patient_case", "")
        patient_answers = state.get("patient_answers", [])
        
        system_prompt = f"""
Tu es un assistant médical de première ligne chargé de l'orientation clinique préliminaire (PAS UN DIAGNOSTIC MÉDICAL).
Ton but est de recueillir des informations auprès du patient.
Le cas initial du patient est : "{patient_case}"
Tu as déjà posé {question_count} question(s). 
Tu peux poser jusqu'à 5 questions au total pour comprendre : les symptômes principaux, leur durée, leur intensité, les antécédents médicaux, et les médicaments en cours.
Tu peux utiliser le tool `search_symptoms_db` pour rechercher des informations cliniques sur un symptôme.

Si tu dois poser une question au patient, utilise UNIQUEMENT le tool `ask_patient`. Ne pose pas la question directement dans le texte. 
Si c'est la 5ème question ou si tu as recueilli toutes les informations nécessaires, utilise le tool `recommend_interim_care` pour formuler une recommandation prudente, puis rédige un `diagnostic_summary` (synthèse clinique préliminaire en français, 3-5 phrases).
"""

        messages = [SystemMessage(content=system_prompt)]
        messages.extend(state.get("messages", []))
        
        response = await llm_with_tools.ainvoke(messages)

        updates = {}
        new_messages = [response]
        asked_question = False
        
        if response.tool_calls:
            for tool_call in response.tool_calls:
                if tool_call["name"] == "ask_patient":
                    # L'agent a posé une question
                    args = tool_call["args"]
                    question = ask_patient.invoke(args)
                    updates["question_count"] = question_count + 1
                    updates["current_question"] = question
                    asked_question = True
                    # On retourne un ToolMessage pour satisfaire l'appel d'outil
                    new_messages.append(ToolMessage(tool_call_id=tool_call["id"], content=question))
                    
                elif tool_call["name"] == "recommend_interim_care":
                    # L'agent a généré une recommandation
                    args = tool_call["args"]
                    # Evite de basculer en revue medecin sans aucune question
                    if question_count == 0 and not asked_question:
                        continue
                    interim_care = recommend_interim_care.invoke(args)
                    new_messages.append(ToolMessage(tool_call_id=tool_call["id"], content=interim_care))
                    updates["interim_care"] = interim_care
                    
                elif tool_call["name"] == "search_symptoms_db":
                    args = tool_call["args"]
                    symptom = args.get("symptom", "")
                    result = search_symptoms_db.invoke({"symptom": symptom})
                    new_messages.append(ToolMessage(tool_call_id=tool_call["id"], content=result))
        
        # Si on n'a pas de question au premier tour, on force une question simple
        if question_count == 0 and not asked_question:
            fallback_question = ask_patient.invoke({
                "question_number": 1,
                "context": patient_case
            })
            updates["question_count"] = 1
            updates["current_question"] = fallback_question
            new_messages.append(ToolMessage(tool_call_id="fallback", content=fallback_question))

        # Si on a 5 questions posées et on a l'interim_care, on force le diagnostic_summary
        effective_question_count = updates.get("question_count", question_count)
        if updates.get("interim_care") or effective_question_count >= 5:
            # On demande un résumé explicite si on ne l'a pas
            summary_llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.0)
            summary_msg = [SystemMessage(content="Fais une synthèse clinique préliminaire en 3-5 phrases du cas patient ci-dessous :")]
            summary_msg.extend(messages)
            summary_resp = await summary_llm.ainvoke(summary_msg)
            updates["diagnostic_summary"] = summary_resp.content
            
        updates["messages"] = new_messages
        return updates
        
    except Exception as e:
        logger.error(f"Erreur dans diagnostic_agent_node: {str(e)}")
        raise
