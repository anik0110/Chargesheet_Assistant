
# import streamlit as st
# import fitz  # PyMuPDF
# from main import run_pipeline

# st.set_page_config(page_title="Smart Chargesheet Assistant", layout="wide")

# st.title("⚖️ Smart Chargesheet Assistant")
# st.markdown("Automated Hindi Chargesheet Analysis and Compliance Review")

# # --- NEW: DUAL INPUT SECTION ---
# st.subheader("📁 Input Document")
# col_pdf, col_text = st.columns(2)

# with col_pdf:
#     uploaded_file = st.file_uploader("Upload Chargesheet (PDF)", type="pdf")

# with col_text:
#     pasted_text = st.text_area("Or Paste Text Manually", height=150, placeholder="Paste here...")

# # Function to extract text from PDF
# def extract_text_from_pdf(file):
#     doc = fitz.open(stream=file.read(), filetype="pdf")
#     text = ""
#     for page in doc:
#         text += page.get_text()
#     return text

# if st.button("Analyze Document"):
#     final_text = ""
    
#     # Priority: PDF first, then Pasted Text
#     if uploaded_file is not None:
#         with st.spinner("Extracting text from PDF..."):
#             final_text = extract_text_from_pdf(uploaded_file)
#     elif pasted_text.strip():
#         final_text = pasted_text
    
#     if not final_text.strip():
#         st.warning("Please upload a PDF or paste some text first!")
#     else:
#         with st.spinner("AI is analyzing the chargesheet..."):
#             result = run_pipeline(final_text)

#             if "error" in result:
#                 st.error(f"Error: {result['error']}")
#             else:
#                 # --- UI DISPLAY CODE (Same as before) ---
#                 col1, col2 = st.columns([2, 1])
#                 with col1:
#                     st.subheader("📌 Structured Summary")
#                     st.json(result["structured_summary"])
#                 with col2:
#                     st.subheader("🔍 Classification")
#                     crime_info = result.get("classification", {})
#                     st.info(f"**Crime Type:** {crime_info.get('display_name', 'Unknown')}")
#                     st.write("**Legal Sections:**")
#                     st.code(", ".join(result.get("legal_sections_detected", [])))

#                 st.divider()
#                 st.subheader("📋 Compliance Checklist Analysis")
#                 checklist = result.get("checklist_analysis", [])
#                 if checklist:
#                     st.table(checklist)
#                 else:
#                     st.info("No missing items identified.")

import os
import tempfile
from dotenv import load_dotenv

# 1. LOAD ENVIRONMENT VARIABLES FIRST!
load_dotenv() 

# 2. Import Streamlit and your pipeline
import streamlit as st
from main import run_pipeline

st.set_page_config(page_title="Smart Chargesheet Assistant", layout="wide")
st.title("⚖️ Smart Chargesheet Assistant")
st.write("Upload a Hindi Chargesheet (PDF or Text) to extract summaries, entities, and evidence images.")

# File uploader
uploaded_file = st.file_uploader("Upload Document", type=["pdf", "txt"])

if st.button("Analyze Document"):
    if uploaded_file is None:
        st.warning("Please upload a file first.")
    else:
        with st.spinner("Analyzing chargesheet using AI..."):
            is_pdf = uploaded_file.name.lower().endswith(".pdf")
            
            # --- Save the uploaded file to a temporary path ---
            # Both PyMuPDF and Gemini API need a real file path, not an in-memory object
            suffix = ".pdf" if is_pdf else ".txt"
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_path = tmp_file.name

            try:
                # --- Run your pipeline ---
                results = run_pipeline(input_source=tmp_path, is_pdf=is_pdf)
                
                if "error" in results:
                    st.error(results["error"])
                else:
                    # --- Create Tabs for neat UI organization ---
                    tab1, tab2, tab3, tab4 = st.tabs([
                        "📋 Case Summary", 
                        "🔍 Entities (Stage 2A)", 
                        "✅ Checklist", 
                        "🖼️ Evidence Images"
                    ])

                    with tab1:
                        st.subheader("Classification")
                        st.success(f"**Crime Type:** {results['classification']['display_name']}")
                        st.subheader("AI Summary")
                        st.json(results["structured_summary"])

                    with tab2:
                        st.subheader("Extracted Legal Entities")
                        entities = results.get("entities", [])
                        if entities:
                            # Streamlit tables look great with lists of dictionaries
                            st.table(entities)
                        else:
                            st.info("No entities were extracted.")

                    with tab3:
                        st.subheader("Procedural Checklist")
                        st.json(results["checklist_analysis"])

                    with tab4:
                        st.subheader("Extracted Evidence & Document Images")
                        extracted_images = results.get("extracted_images", [])
                        
                        if extracted_images:
                            st.success(f"Successfully extracted {len(extracted_images)} image(s).")
                            
                            # Display images in a clean 2-column grid
                            cols = st.columns(2)
                            for i, img in enumerate(extracted_images):
                                with cols[i % 2]:
                                    st.image(img, caption=f"Extracted Image {i + 1}", use_container_width=True)
                        else:
                            if is_pdf:
                                st.info("No images were found in this PDF.")
                            else:
                                st.info("Image extraction is only supported for PDF uploads.")

            except Exception as e:
                st.error(f"An error occurred during processing: {str(e)}")
            
            finally:
                # --- Cleanup the temporary file ---
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)