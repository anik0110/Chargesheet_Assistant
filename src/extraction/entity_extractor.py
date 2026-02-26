# from src.llm.client import call_llm
# from src.utils.json_validator import safe_json_parse


# def build_ner_prompt(text: str):
#     return f"""
# Extract legal entities from the following Hindi chargesheet.

# Return ONLY valid JSON in this format:

# {{
#   "entities": [
#     {{
#       "text": "",
#       "type": "PERSON | LEGAL_SECTION | DATE_TIME | LOCATION | DOCUMENT | AMOUNT",
#       "role": ""
#     }}
#   ]
# }}

# Chargesheet:
# {text}
# """


# def extract_entities(text: str):
#     prompt = build_ner_prompt(text)
#     response = call_llm(prompt)

#     parsed = safe_json_parse(response)

#     if not parsed:
#         return {"entities": []}

#     return parsed
# from src.llm.client import call_llm_with_pdf
# from src.utils.json_validator import safe_json_parse

# def build_ner_prompt():
#     return """
#     Extract structured legal entities from the provided Hindi chargesheet document/text.
    
#     Entity Types to extract:
#     - PERSON: Accused, victim, witness, or officer names.
#     - LEGAL_SECTION: IPC sections, IT Act, NDPS sections, etc.
#     - DATE_TIME: FIR date, occurrence date, arrest date.
#     - LOCATION: Crime scene, police station name.
#     - DOCUMENT: FIR, seizure memo, FSL report, etc.
#     - AMOUNT: Stolen value, drug quantity.

#     For PERSON entities, specify their 'role' (e.g., ACCUSED, VICTIM, WITNESS, OFFICER).
#     For DATE_TIME entities, specify the 'event' (e.g., FIR_DATE, OCCURRENCE).

#     Return ONLY valid JSON in this format:
#     {
#       "entities": [
#         {
#           "text": "entity text",
#           "type": "PERSON | LEGAL_SECTION | DATE_TIME | LOCATION | DOCUMENT | AMOUNT",
#           "role": "optional role",
#           "event": "optional event description"
#         }
#       ]
#     }
#     """

# def extract_entities(text: str = None, pdf_path: str = None):
#     prompt = build_ner_prompt()
    
#     try:
#         # Call the unified LLM client supporting both text and PDFs
#         response_text = call_llm_with_pdf(
#             prompt=prompt,
#             text_content=text,
#             pdf_path=pdf_path
#         )

#         # Parse the JSON response
#         parsed = safe_json_parse(response_text)

#         if not parsed or "entities" not in parsed:
#             return {"entities": []}

#         return parsed
        
#     except Exception as e:
#         print(f"❌ AI Debug: NER Extraction Error -> {str(e)}")
#         return {"entities": []}

import re
import json
from src.llm.client import call_llm_with_pdf

def build_ner_prompt():
    return """
    Extract structured legal entities from the provided Hindi chargesheet document/text.
    
    Entity Types to extract:
    - PERSON: Accused, victim, witness, or officer names.
    - LEGAL_SECTION: IPC sections, IT Act, NDPS sections, etc.
    - DATE_TIME: FIR date, occurrence date, arrest date.
    - LOCATION: Crime scene, police station name.
    - DOCUMENT: FIR, seizure memo, FSL report, etc.
    - AMOUNT: Stolen value, drug quantity.

    For PERSON entities, specify their 'role' (e.g., ACCUSED, VICTIM, WITNESS, OFFICER).
    For DATE_TIME entities, specify the 'event' (e.g., FIR_DATE, OCCURRENCE).

    Return ONLY valid JSON in this exact format. Do not add markdown backticks:
    {
      "entities": [
        {
          "text": "entity text",
          "type": "PERSON",
          "role": "optional role",
          "event": "optional event description"
        }
      ]
    }
    """

def extract_entities(text: str = None, pdf_path: str = None):
    prompt = build_ner_prompt()
    
    try:
        response_text = call_llm_with_pdf(
            prompt=prompt,
            text_content=text,
            pdf_path=pdf_path
        )

        if not response_text:
            return {"entities": []}

        # Safely extract the JSON block using Regex to bypass markdown formatting (```json ... ```)
        json_match = re.search(r"\{.*\}", response_text, re.DOTALL)
        
        if not json_match:
            print(f"❌ AI Debug: No JSON found in NER response. Raw: {response_text}")
            return {"entities": []}

        json_text = json_match.group()
        
        # Parse it
        parsed = json.loads(json_text)

        if not parsed or "entities" not in parsed:
            return {"entities": []}

        return parsed
        
    except Exception as e:
        print(f"❌ AI Debug: NER Extraction Error -> {str(e)}")
        return {"entities": []}