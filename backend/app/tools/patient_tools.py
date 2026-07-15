from langchain_core.tools import tool

@tool
def ask_patient(question_number: int, context: str) -> str:
    """
    Génère la question numéro `question_number` à poser au patient.
    `context` contient les réponses précédentes.
    Retourne la question formulée en français, claire et empathique.
    """
    # Ce tool est utilisé par l'agent pour structurer sa question.
    # Il fournit une question claire selon l'etape.
    questions = {
        1: "Depuis quand les symptomes ont-ils commence et comment evoluent-ils ?",
        2: "Quelle est l'intensite des symptomes (legere, moderee, severe) ?",
        3: "Y a-t-il d'autres symptomes associes (fievre, douleur, essoufflement, etc.) ?",
        4: "Avez-vous des antecedents medicaux importants ou prenez-vous des medicaments ?",
        5: "Avez-vous remarque des signes d'alerte (douleur thoracique, malaise, sang, etc.) ?"
    }
    question = questions.get(question_number, "Pouvez-vous donner plus de details sur vos symptomes ?")
    if context:
        return f"{question}"
    return question
