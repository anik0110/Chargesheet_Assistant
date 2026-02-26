def build_summary_prompt(text: str):
    return f"""
Extract structured legal information from the following Hindi chargesheet text.

Return ONLY valid JSON in this format:

{{
  "fir_number": "",
  "fir_date": "",
  "police_station": "",
  "accused": [],
  "victims": [],
  "legal_sections": [],
  "incident_summary": ""
}}

Chargesheet Text:
{text}
"""