import json
import os
from mcp.server.fastmcp import FastMCP

# Initialisation du serveur MCP
mcp = FastMCP("Medical Symptoms MCP Server")

DB_PATH = os.path.join(os.path.dirname(__file__), "data", "symptoms_db.json")

def load_db():
    if os.path.exists(DB_PATH):
        with open(DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

@mcp.tool()
def search_symptoms(symptom: str) -> str:
    """
    Recherche un symptôme dans la base de données.
    Retourne les informations cliniques associées sous forme de texte.
    """
    db = load_db()
    symptom_key = symptom.lower()
    
    # Recherche basique par correspondance exacte ou sous-chaîne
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

if __name__ == "__main__":
    # Exécution du serveur en mode stdio
    mcp.run(transport='stdio')
