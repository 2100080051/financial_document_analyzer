# Financial Document Analyzer – Debug Challenge (VWO Internship)

This repository contains the **fixed and working version** of the Financial Document Analyzer project that was originally provided for the VWO Internship Debug Challenge.  
The system analyzes uploaded financial PDF reports and produces a structured summary including revenue, margins, guidance, risks, and an investment recommendation.

---

## ✅ Bugs Found & Fixes

### 1. **Dependency Conflicts**
- Original `requirements.txt` had multiple conflicts:
  - `onnxruntime` version mismatch (`1.18.0` vs CrewAI’s required `1.22.0`).
  - `google-api-core` pinned to incompatible version.
  - `opentelemetry-sdk` conflict (`1.25.0` vs `1.30.0`).
  - `pydantic_core` mismatch.
- **Fix**: Relaxed versions / removed strict pins → installed latest compatible versions.

### 2. **Broken Imports**
- `from crewai_tools.tools.serper_dev_tool import SerperDevTool` not available.
- `Pdf` reader class missing in `tools.py`.
- **Fix**: Replaced with a custom PDF reader (`PyPDF2`) + removed unused tools.

### 3. **LLM Provider Error**
- Error:  
  ```
  litellm.BadRequestError: LLM Provider NOT provided.
  ```
- Cause: CrewAI internally created `crewai.llm.OpenAI` instead of using our config.
- **Fix**: Wrote a custom `OpenAILLMWrapper` using the official `openai` SDK.  
  This bypasses LiteLLM provider errors completely.

### 4. **FastAPI Issues**
- Missing `python-multipart` for file uploads.
- **Fix**: Added to `requirements.txt`.

---

## ⚙️ Setup Instructions

### 1. Clone Repo
```bash
git clone https://github.com/<2100080051>/financial-document-analyzer-debug.git
cd financial-document-analyzer-debug
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
# or
source .venv/bin/activate  # Linux/Mac
```

### 3. Install Requirements
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Create `.env` in project root:
```dotenv
OPENAI_API_KEY=sk-your-openai-key
MODEL_NAME=gpt-4o-mini
```

---

## ▶️ Run the API
```bash
uvicorn main:app --reload
```

Open Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 📡 API Documentation

### **POST** `/analyze`
Upload a PDF and query for financial analysis.

**Request (multipart/form-data):**
- `file`: PDF file (required).
- `query`: string query (optional, default = *"Focus on revenue, margins, guidance, and key risks"*)

**Example cURL:**
```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@TSLA-Q2-2025-Update.pdf;type=application/pdf" \
  -F "query=Focus on revenue, margins, guidance, and key risks"
```

**Example Response:**
```json
{
  "status": "success",
  "query": "Focus on revenue, margins, guidance, and key risks",
  "analysis": {
    "company": "Tesla Inc",
    "period": "Q2 2025",
    "metrics": {
      "revenue": "$24.3B",
      "gross_margin": "17.2%",
      "operating_margin": "10.8%"
    },
    "highlights": [
      "Revenue grew 12% YoY",
      "Margins contracted due to raw material costs",
      "Guidance: 2M vehicle deliveries FY2025"
    ],
    "risks": [
      "Supply chain disruptions",
      "EV competition intensifying",
      "Regulatory headwinds in EU/China"
    ],
    "recommendation": "Hold – growth remains solid but margin pressure persists"
  },
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}
```

---

## 🌟 Bonus (Optional Improvements)
- **Queue Worker Model**: Celery + Redis for handling concurrent requests.
- **Database Integration**: Store analysis results into SQLite/Postgres.

---
## 📸 Screenshots

### Swagger UI
![Swagger Docs](images/docs_screenshot.png)

### Example Response
![Sample Output](images/sample_output.png)

![Sample Output](images/sample_output1.png)



## 👨‍💻 Author
Sri Sai Nikshith Mummidivarapu  
Submission for **VWO Internship – Generative AI Debug Challenge**
