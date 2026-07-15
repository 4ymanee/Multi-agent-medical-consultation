from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from app.state import MedicalState
import logging

logger = logging.getLogger(__name__)

async def report_agent_node(state: MedicalState) -> dict:
    """
    Nœud de l'agent de génération de rapport.
    Génère un rapport final structuré en français.
    """
    try:
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
        
        diagnostic_summary = state.get("diagnostic_summary", "")
        interim_care = state.get("interim_care", "")
        physician_treatment = state.get("physician_treatment", "")
        patient_case = state.get("patient_case", "")
        patient_info = state.get("patient_info", {})
        patient_answers = state.get("patient_answers", [])
        messages = state.get("messages", [])
        
        # Extraction des questions posées par l'agent
        questions = []
        ask_patient_call_ids = {"fallback"}
        for msg in messages:
            if getattr(msg, "type", "") == "ai" and hasattr(msg, "tool_calls"):
                for tc in msg.tool_calls:
                    if tc.get("name") == "ask_patient":
                        ask_patient_call_ids.add(tc.get("id"))
            elif getattr(msg, "type", "") == "tool" and getattr(msg, "tool_call_id", "") in ask_patient_call_ids:
                questions.append(msg.content)
                
        qa_pairs = []
        for i in range(max(len(questions), len(patient_answers))):
            q = questions[i] if i < len(questions) else "Question non trouvée"
            a = patient_answers[i] if i < len(patient_answers) else "Pas de réponse"
            qa_pairs.append(f"**Question :** {q}\n**Réponse :** {a}")
            
        answers_text = "\n\n".join(qa_pairs) if qa_pairs else "Aucune question posée."
        
        system_prompt = """Tu es un assistant médical en charge de la rédaction du rapport clinique final.
Tu dois générer un rapport final structuré en français avec EXACTEMENT les sections suivantes :
1. Informations du patient : nom, prénom, âge, poids, etc. (à extraire du cas initial si présent, sinon indiquer "Non précisé").
2. Questions posées par l'agent et réponses du patient.
3. Synthèse générée par l'agent.
4. Avis du médecin : précise explicitement s'il a approuvé la synthèse/recommandation ou s'il l'a modifiée, en détaillant son avis.
5. Mention légale (exactement : "Ce système ne remplace pas une consultation médicale.")

Assure-toi que la présentation soit professionnelle et utilise le format Markdown.
"""

        patient_info_str = "Non précisé"
        if patient_info:
            parts = []
            if patient_info.get("name"): parts.append(f"Nom : {patient_info.get('name')}")
            if patient_info.get("age"): parts.append(f"Âge : {patient_info.get('age')}")
            if patient_info.get("weight"): parts.append(f"Poids : {patient_info.get('weight')}")
            if patient_info.get("history"): parts.append(f"Antécédents : {patient_info.get('history')}")
            if parts:
                patient_info_str = ", ".join(parts)

        human_prompt = f"""Voici les informations de la session :
- Informations du patient : {patient_info_str}
- Cas initial (symptômes) : {patient_case}
- Échange (Questions de l'agent et Réponses du patient) :
{answers_text}
- Synthèse clinique (agent) : {diagnostic_summary}
- Recommandation intermédiaire (agent) : {interim_care}
- Avis du médecin : {physician_treatment}

Rédige le rapport complet en respectant strictement les sections demandées."""

        prompt_messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=human_prompt)
        ]
        
        response = await llm.ainvoke(prompt_messages)
        
        return {
            "final_report": response.content,
            "messages": [response]
        }
    except Exception as e:
        logger.error(f"Erreur dans report_agent_node: {str(e)}")
        raise
