import os
import json
from dotenv import load_dotenv

# Initialize environment variables at the very beginning
load_dotenv()

from src.preprocessing.cleaner import clean_text
from src.config.loader import load_checklists
from src.extraction.summary_extractor import extract_summary
from src.extraction.section_extractor import extract_legal_sections
from src.classification.crime_classifier import classify_crime
from src.checklist.semantic_checker import semantic_check

def run_pipeline(raw_text: str):
    """
    Orchestrates the analysis by merging AI-extracted data with rule-based detection.
    """
    if not raw_text or raw_text.strip() == "":
        return {"error": "Empty input text"}

    # 1. Load Data from checklist.json
    checklists = load_checklists()

    # 2. Clean Input Text
    cleaned_text = clean_text(raw_text)

    # 3. AI Extraction (Critical Step)
    # If this fails, summary will be None, triggering the fallback.
    summary = extract_summary(cleaned_text)
    
    ai_available = True
    if not summary:
        ai_available = False
        # The fallback you're currently seeing
        summary = {
            "accused_name": "Detection Error (Check API/Internet)",
            "victim_name": "Check Document",
            "incident_date": "N/A",
            "legal_sections": [],
            "brief_summary": "AI summary currently unavailable. Relying on Regex for classification."
        }

    # 4. Hybrid Legal Section Extraction
    # Merges sections found by AI and those found by Regex rules.
    rule_sections = extract_legal_sections(cleaned_text)
    combined_sections = list(set(summary.get("legal_sections", []) + rule_sections))

    # 5. Crime Classification
    crime_type = classify_crime(combined_sections, checklists)
    
    crime_data = checklists.get(crime_type, {})
    classification_output = {
        "crime_type": crime_type,
        "display_name": crime_data.get("display_name", "Unknown Crime Type")
    }

    # 6. Checklist Validation (Requirement Check)
    checklist_output = []
    if crime_type != "UNKNOWN":
        # Extracts specific required_items for the detected crime_type
        required_items = crime_data.get("required_items", [])
        # Passes text and items list to the semantic checker
        checklist_output = semantic_check(cleaned_text, required_items)

    return {
        "structured_summary": summary,
        "ai_status": "Connected" if ai_available else "Disconnected (Using Rules)",
        "classification": classification_output,
        "legal_sections_detected": combined_sections,
        "checklist_analysis": checklist_output
    }