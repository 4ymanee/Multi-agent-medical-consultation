# Medical Multi-Agent Consultation

Application d'orientation clinique preliminaire basee sur un workflow multi-agents avec LangGraph.

## Stack
- Backend API: FastAPI + LangGraph
- Frontend: React + TypeScript + Vite
- Outils cliniques: MCP server (base locale des symptomes)

## Prerequis
- Python 3.10+
- Node.js 18+
- Une cle API OpenAI valide

## Configuration
Creer un fichier `.env` a la racine du projet avec au minimum:

```env
OPENAI_API_KEY=your_openai_api_key
```

Le backend charge automatiquement ce fichier via `python-dotenv`.

## Demarrage rapide (local)

Ouvrir 3 terminaux depuis la racine du projet.

### 1. Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
uvicorn app.api:app --reload --port 8000
```

API disponible sur: `http://localhost:8000`

### 2. Frontend (React)
```bash
cd frontend
npm install
npm run dev
```

Frontend disponible sur: `http://localhost:5173`

### 3. MCP Server (optionnel mais recommande)
```bash
cd mcp_server
python server.py
```

## Structure du projet
```text
backend/      # API FastAPI + graphe LangGraph + nodes/agents
frontend/     # Application React (workflow patient -> medecin -> rapport)
mcp_server/   # Serveur MCP + base des symptomes
```

## Scenarios de test

### Cas 1 - Syndrome respiratoire simple
- Cas initial: "Je tousse depuis 3 jours avec un leger mal de gorge."
- Attendu: questions de clarification, recommandation repos/hydratation, rapport final rassurant.

### Cas 2 - Cas avec red flags
- Cas initial: "J'ai une forte douleur thoracique irradiant dans le bras gauche depuis 1h."
- Attendu: triage prudent, recommendation urgente, escalade medecin.

### Cas 3 - Cas benin
- Cas initial: "J'ai un leger rhume depuis hier, nez qui coule, pas de fievre."
- Attendu: synthese benigne, conseils standards, rapport final simple.

## Securite
- Le fichier `.env` est ignore par Git.
- Ne jamais committer de cles API ni de secrets.
