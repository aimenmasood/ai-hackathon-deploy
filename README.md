# Nexus Copilot | Opportunity Inbox Copilot

An enterprise-grade AI extraction and deterministic ranking engine for career opportunities from unstructured text.

## Features
- **Neural Extraction**: Deep-reads raw text (emails, job posts) to identify roles, deadlines, and skill prerequisites using Gemini.
- **Deterministic Mapping**: Cross-references opportunities with student profiles for precision matching.
- **Actionable Insights**: Generates priority scores and personalized strategies.
- **Cyber-Luxe UI**: A sophisticated, glassmorphic dashboard built with Streamlit.

## Setup

### 1. Prerequisites
- Python 3.9 or higher
- A Google Gemini API Key

### 2. Installation
Clone the repository and install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Usage
1. **Start the Backend**:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
2. **Start the Frontend**:
   ```bash
   streamlit run app.py
   ```
3. Open `http://localhost:8501` in your browser.

## Tech Stack
- **Backend**: FastAPI, Google GenAI SDK
- **Frontend**: Streamlit, Plotly, Lottie
- **AI**: Gemini 2.5 Flash / 1.5 Flash
