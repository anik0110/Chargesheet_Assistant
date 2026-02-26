import streamlit as st
import fitz  # PyMuPDF
from main import run_pipeline

st.set_page_config(page_title="Smart Chargesheet Assistant", layout="wide")

st.title("⚖️ Smart Chargesheet Assistant")
st.markdown("Automated Hindi Chargesheet Analysis and Compliance Review")

# --- NEW: DUAL INPUT SECTION ---
st.subheader("📁 Input Document")
col_pdf, col_text = st.columns(2)

with col_pdf:
    uploaded_file = st.file_uploader("Upload Chargesheet (PDF)", type="pdf")

with col_text:
    pasted_text = st.text_area("Or Paste Text Manually", height=150, placeholder="Paste here...")

# Function to extract text from PDF
def extract_text_from_pdf(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

if st.button("Analyze Document"):
    final_text = ""
    
    # Priority: PDF first, then Pasted Text
    if uploaded_file is not None:
        with st.spinner("Extracting text from PDF..."):
            final_text = extract_text_from_pdf(uploaded_file)
    elif pasted_text.strip():
        final_text = pasted_text
    
    if not final_text.strip():
        st.warning("Please upload a PDF or paste some text first!")
    else:
        with st.spinner("AI is analyzing the chargesheet..."):
            result = run_pipeline(final_text)

            if "error" in result:
                st.error(f"Error: {result['error']}")
            else:
                # --- UI DISPLAY CODE (Same as before) ---
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.subheader("📌 Structured Summary")
                    st.json(result["structured_summary"])
                with col2:
                    st.subheader("🔍 Classification")
                    crime_info = result.get("classification", {})
                    st.info(f"**Crime Type:** {crime_info.get('display_name', 'Unknown')}")
                    st.write("**Legal Sections:**")
                    st.code(", ".join(result.get("legal_sections_detected", [])))

                st.divider()
                st.subheader("📋 Compliance Checklist Analysis")
                checklist = result.get("checklist_analysis", [])
                if checklist:
                    st.table(checklist)
                else:
                    st.info("No missing items identified.")