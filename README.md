# 🔬 ResearchOS — Multi-Agent Deep Research Assistant

> **A production-inspired LLM Engineering project for autonomous research, RAG, tool calling, fact checking, critique, and evaluation.**

ResearchOS is a full-stack **Multi-Agent Research Assistant** designed to demonstrate how modern LLM applications can move beyond a simple chatbot.

Instead of sending one prompt to an LLM and displaying the response, ResearchOS breaks a research task into multiple specialized stages:

```text
User Query
    │
    ▼
┌───────────────┐
│ Planner Agent │
└───────┬───────┘
        ▼
┌────────────────┐
│ Research Agent │ ───────► Web Search
└───────┬────────┘
        ▼
┌─────────────────┐
│  RAG Retriever  │ ───────► Uploaded Documents
└───────┬─────────┘
        ▼
┌─────────────────┐
│ Analyst Agent   │
└───────┬─────────┘
        ▼
┌────────────────────┐
│ Fact Checker Agent │
└────────┬───────────┘
         ▼
┌────────────────┐
│ Critic Agent   │
└────────┬───────┘
         ▼
┌────────────────┐
│ Writer Agent   │
└────────┬───────┘
         ▼
┌─────────────────┐
│ Evaluator Agent │
└────────┬────────┘
         ▼
    Final Report
```

---

## ✨ Key Features

### 🤖 Multi-Agent Orchestration
ResearchOS uses specialized agents instead of one monolithic LLM prompt.

Agents include:

- **Planner** — breaks the user's question into research sub-questions.
- **Researcher** — searches external sources for supporting evidence.
- **RAG Retriever** — retrieves relevant information from uploaded documents.
- **Analyst** — synthesizes evidence and identifies important findings.
- **Fact Checker** — identifies unsupported or questionable claims.
- **Critic** — reviews the research for weaknesses and missing evidence.
- **Writer** — creates the final structured research report.
- **Evaluator** — calculates research quality metrics.

### 🔎 Deep Research Mode

A complex question is automatically converted into multiple research queries.

Example:

```text
Research:
"Compare the best LLM frameworks for production applications."

        ↓

1. Architecture and orchestration
2. Tool calling capabilities
3. Multi-agent support
4. Reliability and production readiness
```

Each research branch can retrieve multiple sources before the final report is generated.

### 🌐 Web Search Tool

ResearchOS supports live web research through **Tavily**.

When `TAVILY_API_KEY` is configured, the Research Agent can retrieve:

- Source titles
- URLs
- Relevant snippets
- Multiple sources per research question

Without a Tavily key, the application falls back to deterministic demo data so the workflow can still be tested locally.

### 📚 RAG Document Intelligence

Users can provide their own knowledge base through:

- PDF
- DOCX
- TXT
- Markdown

The ingestion pipeline:

```text
Document
   ↓
Text Extraction
   ↓
Chunking
   ↓
TF-IDF Retrieval
   ↓
Relevant Context
   ↓
LLM Analysis
```

This makes it possible to combine **external research + private documents** in the same workflow.

### 🧠 Grounded Generation

The system passes retrieved evidence into the analysis and writing stages rather than relying only on the model's internal knowledge.

The application also exposes:

- Retrieved chunks
- Source URLs
- Fact-checking output
- Critic feedback
- Evaluation metrics

### 🕵️ Fact Checking

The Fact Checker Agent reviews the generated analysis and searches for:

- Unsupported claims
- Missing evidence
- Potential contradictions
- Claims requiring primary-source verification

### 🧑‍⚖️ Critic / Review Agent

Before the final report is produced, a dedicated Critic Agent reviews the research.

It looks for:

- Weak reasoning
- Missing evidence
- Incomplete comparisons
- Unsupported conclusions
- Areas where uncertainty should be stated

### 📊 Evaluation Dashboard

ResearchOS calculates lightweight quality metrics including:

| Metric | Purpose |
|---|---|
| Grounding | Measures how strongly the report is connected to retrieved evidence |
| Citation Coverage | Estimates source/citation coverage |
| Retrieval Quality | Measures the amount of relevant retrieved context |
| Source Diversity | Measures source breadth |
| Hallucination Risk | Estimates risk based on available evidence |

These metrics are intentionally transparent and can be replaced with a more advanced evaluation framework later.

---

# 🏗️ Architecture

```text
                    ┌─────────────────┐
                    │   React UI      │
                    │  ResearchOS     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ FastAPI Backend │
                    └────────┬────────┘
                             │
                     Agent Workflow
                             │
       ┌─────────────────────┼──────────────────────┐
       ▼                     ▼                      ▼
   Planner              Web Search                 RAG
       │                     │                      │
       └─────────────────────┼──────────────────────┘
                             ▼
                         Analyst
                             │
                             ▼
                       Fact Checker
                             │
                             ▼
                           Critic
                             │
                             ▼
                           Writer
                             │
                             ▼
                         Evaluator
                             │
                             ▼
                       Final Report
```

---

# 🛠️ Tech Stack

## Frontend

- **React**
- **Vite**
- JavaScript
- CSS
- Responsive dashboard UI

## Backend

- **Python**
- **FastAPI**
- Pydantic
- Python async API support

## LLM

- **OpenAI API**
- Configurable model through `.env`

## Agent Orchestration

- **LangGraph**
- Specialized agent workflow

## RAG

- Scikit-learn
- TF-IDF retrieval
- Document chunking
- PDF extraction with PyPDF
- DOCX extraction with python-docx

## Web Research

- **Tavily Search API**

---

# 📁 Project Structure

```text
researchos-v2/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── workflow.py
│   │   ├── llm.py
│   │   ├── tools.py
│   │   ├── rag.py
│   │   ├── ingest.py
│   │   └── eval.py
│   │
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   └── style.css
│   │
│   ├── index.html
│   └── package.json
│
└── README.md
```

---

# 🚀 Getting Started

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/multi-agent-research-assistant.git
cd multi-agent-research-assistant
```

---

## 2. Backend Setup

Open a terminal:

```bash
cd backend
```

Create a virtual environment:

### Windows

```powershell
py -3.13 -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then:

```powershell
.\.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create:

```text
backend/.env
```

Add:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
TAVILY_API_KEY=your_tavily_api_key
```

### Important

Never commit your real `.env` file to GitHub.

Use `.env.example` as the public template.

---

# ▶️ Start Backend

From the `backend` directory:

```bash
uvicorn app.main:app --reload
```

Backend will be available at:

```text
http://127.0.0.1:8000
```

Health check:

```text
http://127.0.0.1:8000/api/health
```

---

# 🎨 Start Frontend

Open a second terminal:

```bash
cd frontend
```

Install packages:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the Vite URL shown in the terminal, usually:

```text
http://localhost:5173
```

---

# 🧪 Testing the Application

## Test 1 — Multi-Agent LLM Research

Use:

```text
Research the best LLM frameworks for production applications in 2026. Compare LangGraph, CrewAI, AutoGen, and OpenAI Agents SDK. Consider architecture, tool calling, multi-agent orchestration, reliability, observability, and production use cases.
```

Leave the document field empty if you want to test web research.

---

## Test 2 — RAG

Research question:

```text
What are the best approaches for building production-ready RAG systems?
```

Upload a PDF, DOCX, TXT, or MD containing information about RAG.

ResearchOS will:

```text
Upload
   ↓
Extract text
   ↓
Chunk
   ↓
Retrieve relevant chunks
   ↓
Combine with web evidence
   ↓
Analyze
   ↓
Fact check
   ↓
Write report
```

---

## Test 3 — Combined Web + RAG Research

Question:

```text
Compare traditional RAG, hybrid search, reranking, and agentic RAG for production systems.
```

Upload your own RAG documentation.

The system will combine:

```text
Your Documents
       +
Web Research
       ↓
Evidence Pool
       ↓
Analysis
       ↓
Fact Check
       ↓
Critic
       ↓
Final Report
```

---

# 📄 Supported Documents

| Format | Supported |
|---|---|
| PDF | ✅ |
| DOCX | ✅ |
| TXT | ✅ |
| Markdown | ✅ |

---

# 🔐 Security

API keys should always be stored in environment variables.

Do **not** commit:

```text
.env
.venv/
node_modules/
__pycache__/
```

Recommended `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
node_modules/
dist/
```

---

# 🔌 API Endpoints

## Health

```http
GET /api/health
```

Example:

```json
{
  "status": "ok",
  "version": "2.0"
}
```

## Upload Document

```http
POST /api/upload
```

Accepts:

- PDF
- DOCX
- TXT
- MD

## Research

```http
POST /api/research
```

Request:

```json
{
  "query": "Compare React and Vue",
  "documents": [],
  "deep": true
}
```

The endpoint returns:

- Research plan
- Agent execution trace
- Retrieved documents
- Web sources
- Analysis
- Fact-check output
- Critic output
- Final report
- Evaluation metrics

---

# 📈 Example Output

```text
EXECUTION TRACE

✓ Planner
  4 research questions created

✓ Researcher
  18 sources collected

✓ RAG Retriever
  6 relevant chunks retrieved

✓ Analyst
  Evidence synthesis completed

✓ Fact Checker
  Claims reviewed

✓ Critic
  Research weaknesses identified

✓ Writer
  Final report generated

✓ Evaluator
  Quality metrics calculated
```

---

# 🎯 Why This Is an LLM Engineering Project

This project demonstrates several skills expected from modern LLM Engineers:

### LLM Application Development
- Prompt design
- Context construction
- Structured agent workflows
- Grounded generation

### Agentic AI
- Multi-agent orchestration
- Planning
- Tool usage
- Critic/reviewer loops
- Specialized agents

### RAG
- Document ingestion
- Chunking
- Retrieval
- Context augmentation

### AI Evaluation
- Grounding
- Citation coverage
- Retrieval quality
- Hallucination-risk estimation

### Backend Engineering
- FastAPI
- REST APIs
- Async file processing
- Environment configuration

### Frontend Engineering
- React
- Vite
- Interactive research dashboard
- Agent execution visualization

---

# 🔮 Future Improvements

Possible next iterations:

- [ ] PostgreSQL / pgvector
- [ ] Chroma or Qdrant vector database
- [ ] Cross-encoder reranking
- [ ] Streaming agent responses
- [ ] Real-time WebSocket execution trace
- [ ] Persistent research history
- [ ] Follow-up conversational research
- [ ] Human-in-the-loop approval
- [ ] Advanced LLM-as-a-judge evaluation
- [ ] OpenTelemetry tracing
- [ ] LangSmith integration
- [ ] Authentication
- [ ] Docker deployment
- [ ] Cloud deployment
- [ ] Automated evaluation datasets
- [ ] Cost and token tracking

---


# 🌐 Deployment

ResearchOS is designed for a simple production deployment:

```text
GitHub
 ├── Frontend → Vercel
 └── Backend  → Render
                  ├── OpenAI
                  └── Tavily
```

## Deploy Backend to Render

1. Push this repository to GitHub.
2. Create a new **Web Service** on Render.
3. Select the GitHub repository.
4. Render can use the included `render.yaml`, or configure:
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables:
   ```text
   OPENAI_API_KEY=your_key
   OPENAI_MODEL=gpt-4o-mini
   TAVILY_API_KEY=your_key
   FRONTEND_URLS=https://YOUR-FRONTEND.vercel.app
   ```
6. Deploy.
7. Verify:
   ```text
   https://YOUR-BACKEND.onrender.com/api/health
   ```

## Deploy Frontend to Vercel

1. Import the same GitHub repository into Vercel.
2. Set **Root Directory** to:
   ```text
   frontend
   ```
3. Vercel automatically detects Vite.
4. Add:
   ```text
   VITE_API_URL=https://YOUR-BACKEND.onrender.com
   ```
5. Deploy.

The included `frontend/vercel.json` keeps React routes working on refresh.

## After Deployment

Update the Render `FRONTEND_URLS` value to the final Vercel URL:

```text
FRONTEND_URLS=https://your-final-app.vercel.app
```

Then redeploy/restart the backend.

### Important security rule

Never put `OPENAI_API_KEY` or `TAVILY_API_KEY` in React/Vite environment variables.

Only the backend should receive those secrets.

`VITE_API_URL` is safe to expose because it contains only the public backend URL.

# 📌 Resume Description

### Multi-Agent Deep Research Assistant | LLM Engineer Project

**Tech:** Python, FastAPI, React, LangGraph, OpenAI API, RAG, Tavily, Scikit-learn

- Built a multi-agent research assistant using specialized Planner, Researcher, Analyst, Fact Checker, Critic, Writer, and Evaluator agents.
- Implemented RAG-based document retrieval for PDF, DOCX, TXT, and Markdown knowledge sources and combined private context with web research.
- Integrated tool-based web search and evidence-grounded report generation with source attribution and lightweight evaluation metrics.
- Developed a React + FastAPI full-stack interface with agent execution tracing, document upload, research reports, fact checking, and quality evaluation.

---

# 👨‍💻 Author

**Ram Chaudhary**

LLM Engineer | Frontend Developer | Software Engineer

---

## ⭐ If you find this project useful

Give the repository a ⭐ and feel free to extend the architecture with your own agents, tools, evaluators, and retrieval systems.

**ResearchOS is intended as a learning and portfolio project demonstrating modern LLM engineering patterns.**
