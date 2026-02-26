# ⚖️ Smart Chargesheet Review & Summarisation Assistant

> An AI-powered legal tool that transforms messy Hindi Police Chargesheets (Case Diaries / काण्ड दैनिकी) into structured, actionable intelligence — saving hours of manual review for police officers and public prosecutors.

---

## 🚀 What It Does

Traditional chargesheet review is slow, error-prone, and reliant on manual reading of unstructured Hindi OCR output. This tool automates the entire pipeline:

- **Ingests** raw `.txt` or `.pdf` chargesheets (including scanned PDFs with Hindi text and photographs)
- **Extracts** key legal entities: FIR details, accused/victim names, dates, locations, legal sections, and amounts
- **Classifies** the crime type: Theft, Assault, Cyber Fraud, or NDPS
- **Validates** procedural compliance against a ground-truth checklist
- **Displays** embedded evidence images extracted natively from PDFs

---

## 🏆 Hackathon Stage Completion

| Stage | Feature | Status | Notes |
|:------|:--------|:------:|:------|
| Stage 1 | Structured Case Summary | ✅ | FIR details, names, incident summary via LLM |
| Stage 1 | Crime Classification | ✅ | Hybrid AI + Regex (IPC/NDPS sections) |
| Stage 1 | Missing Items Checklist | ✅ | Deterministic validation against `checklist.json` |
| Stage 2A | Named Entity Recognition | ✅ | PERSON, LEGAL_SECTION, DATE_TIME, LOCATION, DOCUMENT, AMOUNT |
| Stage 2B | Semantic Similarity Scoring | ⚠️ | Partial — keyword matching implemented; vector embeddings pending |
| Bonus | Multimodal PDF Support | ✅ | Gemini 2.5 Flash reads text, images, and tables directly from PDFs |

---

## 🧠 Architecture & Pipeline

```
PDF / TXT Input
      │
      ▼
┌─────────────────────────────────────────────────┐
│  1. Multimodal Ingestion                        │
│     PyMuPDF extracts images for UI preview      │
│     Raw PDF → Gemini File API (bypasses OCR)    │
└───────────────────┬─────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────┐
│  2. Text Preprocessing                          │
│     Cleans noise, standardises Hindi sequences  │
└───────────────────┬─────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────┐
│  3. AI Extraction Engine (Gemini)               │
│     Strict JSON prompting + Regex fallback      │
│     → Incident summary (Stage 1)               │
│     → Legal entities (Stage 2A)                │
└───────────────────┬─────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────┐
│  4. Hybrid Rule Engine                          │
│     Deterministic Regex catches IPC/NDPS refs   │
│     Merged with AI findings for 100% accuracy   │
└───────────────────┬─────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────┐
│  5. Procedural Validation                       │
│     Compares against checklist.json             │
│     → PRESENT / MISSING status per document    │
└─────────────────────────────────────────────────┘
```

**Key design decision:** PDFs are sent directly to Gemini's multimodal API rather than through traditional OCR. This allows the model to "see" photographs, broken tables, and handwritten Hindi text — something standard OCR pipelines fail at.

---

## 📁 Project Structure

```
Chargesheet_Assistant/
├── app.py                  # Streamlit frontend UI
├── main.py                 # Core pipeline orchestrator
├── checklist.json          # Ground-truth procedural rules
├── requirements.txt        # Python dependencies
├── .env                    # API key (not committed to git)
├── data/                   # Sample chargesheets for testing
├── src/
│   ├── checklist/          # Semantic and rule-based checkers
│   ├── classification/     # Crime type matching logic
│   ├── config/             # JSON configuration loaders
│   ├── extraction/         # AI prompt builders & Regex extractors
│   ├── llm/                # Gemini multimodal client
│   └── preprocessing/      # Text cleaners and PyMuPDF handlers
└── tests/                  # Pipeline test scripts
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.9+
- A valid [Google Gemini API Key](https://aistudio.google.com/app/apikey)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/chargesheet-assistant.git
cd chargesheet-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

`requirements.txt`:
```
streamlit==1.32.0
python-dotenv==1.0.1
google-genai==0.3.0
PyMuPDF==1.24.1
pillow==10.2.0
scikit-learn==1.4.1.post1
```

### 4. Configure Your API Key

Create a `.env` file in the root directory:

```bash
touch .env
```

Add your key:

```env
GEMINI_API_KEY="AIzaSy...your_actual_api_key_here"
```

> **Note:** The `.env` file is listed in `.gitignore`. No API keys are ever hardcoded in the source, in compliance with hackathon rules.

---

## ▶️ Running the App

```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

### Using the Interface

1. **Upload** a `.txt` or `.pdf` chargesheet using the file uploader
2. Navigate through the result tabs:
   - **📋 Case Summary** — Incident brief and crime classification
   - **🔍 Entities (Stage 2A)** — Structured legal entity table
   - **✅ Checklist** — Procedural document audit
   - **🖼️ Evidence Images** — Photographs and tables extracted from the PDF

---

## 🎥 Demo

| | |
|---|---|
| 📹 **Video Demo** | [Insert YouTube / Drive Link] |
| 🖼️ **Upload & Summary** | [Insert Screenshot] |
| 🖼️ **Entity Extraction** | [Insert Screenshot] |
| 🖼️ **PDF Evidence Images** | [Insert Screenshot] |

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT](LICENSE)
