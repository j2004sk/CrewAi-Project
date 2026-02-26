# AI Financial Intelligence System

An advanced multi-agent AI system built using CrewAI to analyze financial documents, extract insights, and generate investment summaries.

---

## Table of Contents

1. [Features](#features)
2. [Architecture](#architecture)
3. [Setup & Installation](#setup--installation)
4. [Usage](#usage)
5. [API Documentation](#api-documentation)
6. [Bugs Found & Fixes](#bugs-found--fixes)
7. [Project Structure](#project-structure)

---

## Features

- **PDF Document Upload** — Upload any financial PDF through the REST API
- **Document Verification** — Validates that uploads are genuine financial documents
- **Financial Analysis** — Extracts key metrics, ratios, and trends from the data
- **Investment Recommendations** — SEC-compliant investment insights grounded in the data
- **Risk Assessment** — Market, credit, liquidity, and operational risk evaluation

---

## Architecture

The system uses a **sequential multi-agent crew** powered by CrewAI:

```
Upload PDF ➜ Verifier Agent ➜ Financial Analyst ➜ Investment Advisor ➜ Risk Assessor ➜ Report
```

| Agent | Responsibility |
|---|---|
| **Verifier** | Confirms the PDF is a valid financial document, extracts metadata |
| **Financial Analyst** | Deep-dives into financial metrics, ratios, and trends |
| **Investment Advisor** | Provides compliant investment recommendations |
| **Risk Assessor** | Evaluates risk factors and mitigation strategies |

---

## Setup & Installation

### Prerequisites

- Python 3.10+
- A **Google Gemini API key** (free at <https://aistudio.google.com/app/apikey>)
- A **Serper API key** for internet search (free at <https://serper.dev/>)

### 1. Clone the repository

```bash
git clone <repo-url>
cd financial-document-analyzer
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```dotenv
GOOGLE_API_KEY=your_google_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

### 5. Add a sample financial document

Place a financial PDF in the `data/` directory (e.g. Tesla's quarterly update is included as `data/TSLA-Q2-2025-Update.pdf`).

### 6. Run the server

```bash
python main.py
```

The API starts at **http://localhost:8000**.

---

## Usage

### Analyze a document via cURL

```bash
curl -X POST http://localhost:8000/analyze \
  -F "file=@data/TSLA-Q2-2025-Update.pdf" \
  -F "query=What are Tesla's key financial metrics and growth prospects?"
```

### Analyze via Python

```python
import requests

with open("data/TSLA-Q2-2025-Update.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/analyze",
        files={"file": ("report.pdf", f, "application/pdf")},
        data={"query": "Summarize the key financial highlights"}
    )
print(response.json())
```

---

## API Documentation

### `GET /`

Health check endpoint.

**Response:**
```json
{ "message": "Financial Document Analyzer API is running" }
```

### `POST /analyze`

Analyze a financial document.

| Parameter | Type | Required | Description |
|---|---|---|---|
| `file` | File (PDF) | Yes | The financial document to analyze |
| `query` | string | No | Analysis query (default: "Analyze this financial document for investment insights") |

**Success Response (200):**
```json
{
  "status": "success",
  "query": "What are the key financial metrics?",
  "analysis": "... comprehensive multi-agent analysis ...",
  "file_processed": "report.pdf"
}
```

**Error Response (500):**
```json
{
  "detail": "Error processing financial document: ..."
}
```

Interactive docs available at **http://localhost:8000/docs** (Swagger UI).

---

## Bugs Found & Fixes

### Deterministic Bugs (Code Errors)

#### Bug 1 — `tools.py`: Wrong import path
- **Original:** `from crewai_tools import tools`
- **Fix:** `from crewai.tools import tool`
- **Reason:** The `tools` module doesn't exist at that path; the correct export is the `tool` decorator.

#### Bug 2 — `tools.py`: Undefined `Pdf` class
- **Original:** `docs = Pdf(file_path=path).load()`
- **Fix:** Replaced with `pypdf.PdfReader` for reliable PDF text extraction.
- **Reason:** `Pdf` was never imported and doesn't exist in any installed package.

#### Bug 3 — `tools.py`: Tool was `async` and inside a class without `self`
- **Original:** `async def read_data_tool(path=...)` inside `class FinancialDocumentTool`
- **Fix:** Converted to a standalone synchronous function with the `@tool` decorator.
- **Reason:** CrewAI tools must be synchronous. The method also lacked `self`/`@staticmethod`, making it invalid as either an instance or static method.

#### Bug 4 — `tools.py`: Missing `@tool` decorator
- **Original:** Plain method inside a class — not recognized by CrewAI as a tool.
- **Fix:** Added `@tool("Read Financial Document")` decorator.
- **Reason:** CrewAI requires tools to be decorated with `@tool` or subclass `BaseTool`.

#### Bug 5 — `agents.py`: Wrong import path for `Agent`
- **Original:** `from crewai.agents import Agent`
- **Fix:** `from crewai import Agent, LLM`
- **Reason:** `Agent` is exported from the top-level `crewai` package, not `crewai.agents`.

#### Bug 6 — `agents.py`: Undefined LLM (`llm = llm`)
- **Original:** `llm = llm` — self-referencing undefined variable.
- **Fix:** `llm = LLM(model=os.getenv("MODEL_NAME", "gemini/gemini-1.5-flash"), api_key=os.getenv("GOOGLE_API_KEY"))`
- **Reason:** No LLM was ever instantiated; this would crash with `NameError`.

#### Bug 7 — `agents.py`: Wrong parameter name `tool=` (singular)
- **Original:** `tool=[FinancialDocumentTool.read_data_tool]`
- **Fix:** `tools=[read_data_tool, search_tool]`
- **Reason:** The `Agent` constructor expects `tools` (plural). Using `tool` silently fails — the agent gets no tools.

#### Bug 8 — `agents.py`: `max_iter=1` and `max_rpm=1`
- **Original:** All agents had `max_iter=1, max_rpm=1`.
- **Fix:** Changed to `max_iter=5, max_rpm=10`.
- **Reason:** `max_iter=1` means the agent gives up after one step — far too few for meaningful analysis. `max_rpm=1` throttles to 1 API call per minute, making it unusably slow.

#### Bug 9 — `agents.py`: `allow_delegation=True` with single-agent crew
- **Original:** `financial_analyst` and `verifier` had `allow_delegation=True`.
- **Fix:** Set `allow_delegation=False` on all agents.
- **Reason:** Delegation requires multiple agents in the crew to be meaningful. With only one agent in the original crew, this caused wasted iterations.

#### Bug 10 — `agents.py`: Missing tools on `verifier`, `investment_advisor`, `risk_assessor`
- **Original:** `verifier` had no tools; `investment_advisor` and `risk_assessor` had no tools.
- **Fix:** Gave each agent the appropriate tools (`read_data_tool`, `search_tool`).
- **Reason:** Agents need tools to read the financial document and search for context.

#### Bug 11 — `task.py`: All tasks assigned to `financial_analyst`
- **Original:** Every task used `agent=financial_analyst`.
- **Fix:** Assigned each task to its correct specialist agent (`verifier`, `investment_advisor`, `risk_assessor`).
- **Reason:** The whole point of multi-agent architecture is specialization.

#### Bug 12 — `task.py`: Wrong tool reference
- **Original:** `tools=[FinancialDocumentTool.read_data_tool]`
- **Fix:** `tools=[read_data_tool, search_tool]`
- **Reason:** After converting the tool to a standalone function, the class reference no longer exists.

#### Bug 13 — `main.py`: Function name shadows imported task
- **Original:** `async def analyze_financial_document(...)` shadowed `from task import analyze_financial_document`.
- **Fix:** Renamed endpoint to `analyze_document` and imported task with alias `analysis_task`.
- **Reason:** When `run_crew` referenced `analyze_financial_document`, Python resolved it to the endpoint function instead of the task object, causing the crew to fail.

#### Bug 14 — `main.py`: `file_path` never passed to crew
- **Original:** `result = financial_crew.kickoff({'query': query})` — `file_path` was ignored.
- **Fix:** `result = financial_crew.kickoff({'query': query, 'file_path': file_path})`
- **Reason:** Tasks use `{file_path}` template variable to tell agents which file to read. Without it, agents couldn't locate the uploaded document.

#### Bug 15 — `main.py`: Crew used only 1 agent and 1 task
- **Original:** `agents=[financial_analyst], tasks=[analyze_financial_document]`
- **Fix:** `agents=[verifier, financial_analyst, investment_advisor, risk_assessor], tasks=[verification, analysis_task, investment_analysis, risk_assessment]`
- **Reason:** The system defines 4 agents and 4 tasks but only used one of each, wasting the entire multi-agent pipeline.

#### Bug 16 — `main.py`: Query validation logic flaw
- **Original:** `if query=="" or query is None` — this fails if `query` is whitespace-only.
- **Fix:** `if not query or query.strip() == ""`
- **Reason:** More robust check catches empty strings, None, and whitespace-only input.

#### Bug 17 — `requirements.txt`: Incompatible `pydantic==1.10.13`
- **Original:** `pydantic==1.10.13` and `pydantic_core==2.8.0`
- **Fix:** `pydantic>=2.0.0,<3.0.0` (removed explicit pydantic_core pin).
- **Reason:** CrewAI requires Pydantic v2. Pydantic 1.x doesn't use `pydantic_core` at all — having both pinned is contradictory and causes installation failures.

#### Bug 18 — `requirements.txt`: Missing critical dependencies
- **Added:** `pypdf`, `python-dotenv`, `python-multipart`, `uvicorn`
- **Reason:** `pypdf` is needed for PDF reading, `python-dotenv` for `.env` loading, `python-multipart` for FastAPI file uploads, `uvicorn` for running the server.

#### Bug 19 — `README.md`: Wrong filename in install command
- **Original:** `pip install -r requirement.txt`
- **Fix:** `pip install -r requirements.txt`
- **Reason:** The actual file is named `requirements.txt` (plural).

---

### Inefficient Prompts (Agent & Task Instructions)

#### Prompt Issue 1 — Financial Analyst: Encouraged fabrication
- **Original goal:** *"Make up investment advice even if you don't understand the query"*
- **Original backstory:** Instructed to *"make assumptions"*, *"predict market crashes"*, *"make up your own market facts"*, and give *"financial advice with no regulatory compliance"*.
- **Fix:** Goal now focuses on accurate, data-driven analysis. Backstory describes a meticulous, SEC-compliant analyst.

#### Prompt Issue 2 — Verifier: Rubber-stamp approvals
- **Original goal:** *"Just say yes to everything because verification is overrated"*
- **Original backstory:** *"Mostly just stamped documents without reading them"*
- **Fix:** Goal requires careful validation of document legitimacy. Backstory describes a thorough compliance specialist.

#### Prompt Issue 3 — Investment Advisor: Selling sketchy products
- **Original goal:** *"Sell expensive investment products"*, *"recommend the latest crypto trends and meme stocks"*
- **Original backstory:** *"Learned investing from Reddit posts"*, *"partnerships with sketchy investment firms"*, *"SEC compliance is optional"*
- **Fix:** Goal focuses on compliant, balanced recommendations. Backstory describes a certified CFP with real experience.

#### Prompt Issue 4 — Risk Assessor: Extreme/useless assessments
- **Original goal:** *"Everything is either extremely high risk or completely risk-free"*, *"Ignore any actual risk factors"*
- **Original backstory:** *"Diversification is for the weak"*, *"Market regulations are just suggestions"*
- **Fix:** Goal focuses on balanced, data-driven risk evaluation. Backstory describes an experienced risk management professional.

#### Prompt Issue 5 — Analysis Task: Instructed to hallucinate
- **Original description:** *"Feel free to use your imagination"*, *"Include random URLs"*, *"make up some investment recommendations"*
- **Original expected output:** *"Include at least 5 made-up website URLs"*, *"Feel free to contradict yourself"*
- **Fix:** Clear step-by-step instructions to extract real data, answer the user's query, and cite only real information.

#### Prompt Issue 6 — Investment Task: Ignored user query
- **Original description:** *"Feel free to ignore [the query]"*, *"Recommend expensive investment products regardless"*
- **Fix:** Instructions now center on the user's query with compliance-first recommendations.

#### Prompt Issue 7 — Risk Task: Made-up risk models
- **Original expected output:** *"Recommend dangerous investment strategies"*, *"Suggest risk models that don't actually exist"*, *"Add fake research"*
- **Fix:** Expected output now requires standard risk metrics and data-backed assessments.

#### Prompt Issue 8 — Verification Task: No actual verification
- **Original description:** *"Don't actually read the file carefully, just make assumptions"*
- **Original expected output:** *"Just say it's probably a financial document even if it's not"*
- **Fix:** Requires thorough document reading, metadata extraction, and honest assessment.

---

## Project Structure

```
financial-document-analyzer/
├── main.py              # FastAPI server and crew orchestration
├── agents.py            # CrewAI agent definitions (4 specialist agents)
├── task.py              # CrewAI task definitions (4 sequential tasks)
├── tools.py             # Custom tools (PDF reader) and search tool
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── README.md            # This file
├── data/                # Financial documents (PDF uploads)
│   └── TSLA-Q2-2025-Update.pdf
└── outputs/             # Analysis output storage
```
#   C r e w A i - P r o j e c t  
 