# 📊 Financial Document Analyzer

A comprehensive AI-powered financial document analysis system built using CrewAI and FastAPI.

Upload a financial PDF (10-K, 10-Q, quarterly update, earnings report, etc.) and receive:

- 📄 Financial metric extraction  
- 📈 Investment recommendations  
- ⚠️ Risk assessment  
- ✅ Document verification  

---

# 📚 Table of Contents

- Features  
- Architecture  
- Tech Stack  
- Setup & Installation  
- Usage  
- API Documentation  
- Bugs Found & Fixes  
- Prompt Engineering Improvements  
- Project Structure  

---

# 🚀 Features

## 📄 PDF Upload API
Upload financial PDFs via REST endpoint.

## ✅ Intelligent Document Verification
Ensures the uploaded file is a valid financial document and extracts metadata.

## 📊 Financial Analysis
Extracts:
- Revenue
- Net income
- Profit margins
- Growth trends
- Financial ratios

## 💼 Investment Recommendations
Provides SEC-compliant, data-backed investment insights.

## ⚠️ Risk Assessment
Evaluates:
- Market Risk  
- Credit Risk  
- Liquidity Risk  
- Operational Risk  

---

# 🏗 Architecture

The system uses a Sequential Multi-Agent Pipeline powered by CrewAI.

```
Upload PDF 
   ➜ Verifier Agent 
   ➜ Financial Analyst 
   ➜ Investment Advisor 
   ➜ Risk Assessor 
   ➜ Final Structured Report
```

## 🤖 Agents & Responsibilities

| Agent | Responsibility |
|--------|--------------|
| Verifier | Validates document authenticity and extracts metadata |
| Financial Analyst | Extracts financial metrics, ratios, and trends |
| Investment Advisor | Provides compliant investment recommendations |
| Risk Assessor | Evaluates risks and mitigation strategies |

---

# 🧠 Tech Stack

- FastAPI
- CrewAI
- Google Gemini (LLM)
- Serper API
- Pydantic v2
- pypdf
- Uvicorn

---

# ⚙️ Setup & Installation

## 📌 Prerequisites

- Python 3.10+
- Google Gemini API Key
- Serper API Key

---

## 1️⃣ Clone the Repository

```bash
git clone <your-repo-url>
cd financial-document-analyzer
```

---

## 2️⃣ Create & Activate Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux

```bash
python -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create `.env` file:

```
GOOGLE_API_KEY=your_google_api_key
SERPER_API_KEY=your_serper_api_key
MODEL_NAME=gemini/gemini-1.5-flash
```

---

## 5️⃣ Add Sample Financial Document

Place your PDF inside:

```
data/
```

Example:

```
data/TSLA-Q2-2025-Update.pdf
```

---

## 6️⃣ Run the Server

```bash
python main.py
```

Server runs at:

```
http://localhost:8000
```

Interactive Swagger Docs:

```
http://localhost:8000/docs
```

---

# 📌 Usage

## 🔹 Using cURL

```bash
curl -X POST http://localhost:8000/analyze \
  -F "file=@data/TSLA-Q2-2025-Update.pdf" \
  -F "query=What are the key financial metrics?"
```

---

## 🔹 Using Python

```python
import requests

with open("data/TSLA-Q2-2025-Update.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/analyze",
        files={"file": ("report.pdf", f, "application/pdf")},
        data={"query": "Summarize key financial highlights"}
    )

print(response.json())
```

---

# 📘 API Documentation

## GET /

Health Check

```json
{
  "message": "Financial Document Analyzer API is running"
}
```

---

## POST /analyze

### Parameters

| Parameter | Type | Required | Description |
|------------|------|----------|-------------|
| file | PDF File | Yes | Financial document to analyze |
| query | String | No | Custom analysis query |

---

### Success Response

```json
{
  "status": "success",
  "query": "What are the key financial metrics?",
  "analysis": "... comprehensive multi-agent analysis ...",
  "file_processed": "report.pdf"
}
```

---

### Error Response

```json
{
  "detail": "Error processing financial document: ..."
}
```

---

# 🐞 Bugs Found & Fixes

## ✅ Deterministic Code Fixes

- Fixed incorrect CrewAI import paths
- Replaced undefined PDF loader with `pypdf.PdfReader`
- Converted async class tool into synchronous standalone tool
- Added missing `@tool` decorator
- Proper LLM initialization using environment variables
- Corrected incorrect `tool=` parameter to `tools=`
- Increased agent iteration & RPM limits
- Disabled unnecessary delegation
- Assigned correct tools to all agents
- Distributed tasks across specialized agents
- Fixed function name shadowing in `main.py`
- Passed `file_path` correctly into crew
- Enabled full 4-agent pipeline
- Improved query validation logic
- Resolved Pydantic version conflicts
- Added missing dependencies
- Corrected README installation typo

---

# 🧠 Prompt Engineering Improvements

The original prompts contained unsafe and hallucination-prone instructions. These were redesigned for:

- Accuracy (no fabricated URLs or fake facts)
- SEC-compliant financial reasoning
- Balanced risk assessment
- Clear agent specialization
- Strict document-based analysis

---

# 📂 Project Structure

```
financial-document-analyzer/
│
├── main.py
├── agents.py
├── task.py
├── tools.py
├── requirements.txt
├── .env.example
├── README.md
│
├── data/
│   └── TSLA-Q2-2025-Update.pdf
│
└── outputs/
```

---

# 🔮 Future Improvements

- Streaming responses
- Structured JSON output
- Frontend dashboard
- Database integration
- Docker support
- Financial ratio visualization

---

# 📌 Summary

This project demonstrates:

- Multi-agent orchestration with CrewAI
- Prompt engineering correction & safety improvements
- FastAPI backend design
- LLM integration with Gemini
- Real-world financial document analysis pipeline
