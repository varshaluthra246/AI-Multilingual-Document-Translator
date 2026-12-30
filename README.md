# Prompt Engineering Real-Time Case Studies — Streamlit

Five independent Streamlit apps based on the five projects in the supplied notebook:

1. Multilingual Document Translator
2. Intelligent Document Summarizer
3. Open-Domain Question Answering
4. Closed-Domain Document QA
5. AI Coding & Machine Learning Assistant

## Tech stack
- Python + Streamlit
- Google Gemini API through the `google-genai` SDK
- pypdf and python-docx for document text extraction
- pandas for CSV schema inspection

## Setup (Windows PowerShell)

```powershell
cd genai_prompt_engineering_streamlit
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml` by copying `.streamlit/secrets.toml.example`, then add your API key:

```toml
GEMINI_API_KEY = "YOUR_REAL_API_KEY"
```

Get a key from Google AI Studio. Never commit or share your real API key.

## Run any project

```powershell
streamlit run app1_translation.py
streamlit run app2_summarizer.py
streamlit run app3_open_qa.py
streamlit run app4_document_qa.py
streamlit run app5_coding_assistant.py
```

Run one command at a time. Streamlit opens the selected app in your browser.

## Deploy on Streamlit Community Cloud
1. Push this project folder to a GitHub repository (do not upload your real `secrets.toml`).
2. In Streamlit Community Cloud, create an app and select the repository.
3. Select one entry point, e.g. `app1_translation.py`.
4. Add `GEMINI_API_KEY` in the app's Secrets settings.
5. Deploy. Create separate Streamlit apps with the other entry-point files if you want five public URLs.

## File handling and limitations
- Translation, summarization and document QA support text-based PDF, DOCX and TXT/MD.
- Scanned/image-only PDFs need OCR before text extraction; this starter version does not include OCR.
- Open-domain QA accepts an optional brief as background but still answers general-knowledge questions.
- Closed-domain QA is a prompt-based context demo. Long documents are truncated to a configured character limit; production RAG should use chunking, embeddings and retrieval.
- The coding assistant reads CSV column names, data types and a few sample values locally. It does not send the entire dataset to Gemini.
- Review generated translations, summaries, answers and code before relying on them.

## Suggested portfolio presentation
Describe these as five GenAI applications demonstrating role-based prompting, instruction constraints, summarization, open/closed-domain QA, and code generation. Do not claim RAG, OCR, citations, or verified accuracy metrics unless you implement and test those capabilities.
