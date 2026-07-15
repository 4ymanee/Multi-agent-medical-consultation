from langchain_core.tools import tool

@tool
def recommend_interim_care(diagnostic_summary: str) -> str:
    """
    Génère une recommandation intermédiaire prudente basée sur la synthèse clinique.
    Peut inclure : repos, hydratation, surveillance, consultation rapide si aggravation.
    Ne pose pas de diagnostic. Reste général et prudent.
    Retourne la recommandation en français.
    """
    return "Recommandation intermédiaire générée"
