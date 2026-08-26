# ResearchOS v2 — Multi-Agent Deep Research Assistant

A portfolio-grade LLM Engineer project with:
- LangGraph orchestration
- Real web search via Tavily (optional)
- RAG document ingestion for PDF/DOCX/TXT/MD
- Chroma-style local retrieval using TF-IDF fallback
- Tool calling
- Claim fact-checking
- Critic/revision loop
- Evaluation dashboard
- Research history
- React + Vite + FastAPI

## Run

### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

## API keys
For live LLM answers set:
OPENAI_API_KEY=...

For live web research set:
TAVILY_API_KEY=...

Without keys, the app still runs in deterministic demo mode so you can test the workflow and UI.

## Test
Question:
"Compare React and Vue for large-scale applications in 2026."

Upload a PDF/DOCX/TXT/MD or paste source notes. The UI shows:
Planner → Search → RAG → Analyst → Fact Checker → Critic → Writer → Evaluator.

## Resume angle
Demonstrates agent orchestration, RAG, tool calling, grounded generation, evaluation, source attribution, and full-stack delivery.
