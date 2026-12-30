import streamlit as st
from common import page_header, model_controls, file_uploader, extract_text, generate, show_result

page_header(1, "AI Multilingual Document Translator",
            "Translate an uploaded document into one or more languages while preserving its meaning and tone.",
            ["Role prompting", "Multilingual prompting", "Output constraints"])
model, temp = model_controls()

left, right = st.columns([1.1, 1])
with left:
    uploaded = file_uploader("Upload source document (PDF / DOCX / TXT)")
    source_language = st.text_input("Source language", "Auto-detect")
    targets = st.multiselect("Target languages",
        ["English","French", "Spanish", "Hindi", "Bengali", "Odia", "Tamil", "Telugu", "Kannada",
         "Malayalam", "Marathi", "Gujarati", "Bhojpuri", "Maithili", "Sanskrit", "German", "Japanese"],
        default=["Hindi", "French", "Spanish"])
    tone = st.selectbox("Translation style", ["Natural and fluent", "Formal", "Simple language", "Professional/business"])
    preserve = st.checkbox("Preserve headings, lists and paragraph structure", True)
with right:
    st.markdown("#### How it works")
    st.info("The app extracts text from your uploaded file and sends a role-based translation prompt to Gemini. Review important translations before publishing.")
    st.markdown("**Prompt strategy**")
    st.code("Role: Expert human translator\nTask: Translate faithfully\nConstraints: Preserve meaning, tone and structure\nOutput: Separate section for each language", language="text")

if uploaded:
    try:
        text = extract_text(uploaded)
        st.success(f"Loaded {uploaded.name} · {len(text):,} characters")
        with st.expander("Preview extracted text"):
            st.text(text[:5000] + ("\n… [preview truncated]" if len(text) > 5000 else ""))
    except Exception as e:
        st.error(str(e)); text = ""
else:
    text = ""

if st.button("🌍 Translate document", type="primary", use_container_width=True):
    if not text.strip(): st.warning("Please upload a readable document first.")
    elif not targets: st.warning("Select at least one target language.")
    else:
        prompt = f"""You are an expert professional translator.
Translate the source content from {source_language} into each of these target languages: {", ".join(targets)}.
Translation style: {tone}.
Requirements:
- Preserve the original meaning. Do not add facts or omit important details.
- Keep names, dates, numbers and technical terms accurate.
- {"Preserve headings, lists and paragraph structure." if preserve else "Use clean, readable paragraphs."}
- Clearly label each language.
- If a phrase is ambiguous, retain the closest faithful meaning rather than inventing context.
SOURCE DOCUMENT:
{text}
Return the translations in clearly separated sections."""
        with st.spinner("Translating with Gemini…"):
            try: show_result(generate(prompt, temp, model), "translated_document.txt")
            except Exception as e: st.error(f"Generation failed: {e}")
