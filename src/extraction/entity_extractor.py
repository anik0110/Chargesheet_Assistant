from src.llm.client import call_llm
from src.utils.json_validator import safe_json_parse


def build_ner_prompt(text: str):
    return f"""
Extract legal entities from the following Hindi chargesheet.

Return ONLY valid JSON in this format:

{{
  "entities": [
    {{
      "text": "",
      "type": "PERSON | LEGAL_SECTION | DATE_TIME | LOCATION | DOCUMENT | AMOUNT",
      "role": ""
    }}
  ]
}}

Chargesheet:
{text}
"""


def extract_entities(text: str):
    prompt = build_ner_prompt(text)
    response = call_llm(prompt)

    parsed = safe_json_parse(response)

    if not parsed:
        return {"entities": []}

    return parsed