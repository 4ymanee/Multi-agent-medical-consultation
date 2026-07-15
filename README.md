# MEDICAL MULTI-AGENT SYSTEM

Ce projet est un système d'orientation clinique préliminaire utilisant LangGraph, FastAPI, MCP et React.


## 🚀 Installation & Démarrage

### 1. Pré-requis
- Python 3.10+
- Node.js 18+
- Clé API OpenAI (`OPENAI_API_KEY`)

### 2. Configuration
Copiez le `.env.example` en `.env` dans le dossier racine ou `backend/` et ajoutez votre clé API.

### 3. Lancement sans Docker

**Backend (FastAPI)**
```bash
cd backend
pip install -r requirements.txt
uvicorn app.api:app --reload --port 8000
```

**Frontend (React)**
```bash
cd frontend
npm install
npm install react-markdown
npm run dev
```

## 🧪 Scénarios de Test

Voici 3 cas pour tester le workflow du système :

**Cas 1 — Syndrome respiratoire simple**
- Cas initial : *"Je tousse depuis 3 jours avec un léger mal de gorge."*
- Vérifier : 5 questions posées, recommandation repos/hydratation, revue médecin, rapport final rassurant.

**Cas 2 — Cas avec red flags**
- Cas initial : *"J'ai une forte douleur thoracique irradiant dans le bras gauche depuis 1h."*
- Vérifier : questions adaptées, interim_care avec "consultation urgente", alerte médecin.

**Cas 3 — Cas bénin**
- Cas initial : *"J'ai un léger rhume depuis hier, nez qui coule, pas de fièvre."*
- Vérifier : synthèse bénigne, recommandation repos, rapport rassurant.
