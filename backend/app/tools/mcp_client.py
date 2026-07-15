import os
import json
import asyncio
from typing import Optional
from langchain_core.tools import tool
import subprocess

@tool
def search_symptoms_db(symptom: str) -> str:
    """
    Interroge la base de données de symptômes via le serveur MCP.
    Retourne les informations cliniques associées au symptôme.
    """
    script_path = os.path.join(os.path.dirname(__file__), "..", "..", "mcp_server", "server.py")
    
    db_path = os.path.join(os.path.dirname(__file__), "..", "..", "mcp_server", "data", "symptoms_db.json")
    try:
        with open(db_path, "r", encoding="utf-8") as f:
            db = json.load(f)
            
        symptom_key = symptom.lower()
        results = {}
        for key, data in db.items():
            if symptom_key in key or key in symptom_key:
                results[key] = data
                
        if not results:
            return f"Aucune information trouvée pour le symptôme: {symptom}"
            
        output = []
        for k, v in results.items():
            red_flags_str = ", ".join(v.get("red_flags", []))
            rec_str = ", ".join(v.get("recommandations", []))
            desc = v.get("description", "")
            output.append(f"Symptôme: {k}\nDescription: {desc}\nRed flags: {red_flags_str}\nRecommandations: {rec_str}")
            
        return "\n\n".join(output)
    except Exception as e:
        return f"Erreur lors de la connexion au serveur MCP: {str(e)}"
