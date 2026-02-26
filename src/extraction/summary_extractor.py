# import os
# import json
# import re
# from google import genai

# def extract_summary(text):
#     api_key = os.getenv("GENAI_API_KEY")
#     if not api_key:
#         print("❌ AI Debug: API Key missing")
#         return None

#     try:
#         # Standard client initialization
#         client = genai.Client(api_key=api_key)
#         model_id = 'gemini-2.5-flash' 

#         # The aggressive, no-nonsense prompt (copied from the working strategy)
#         prompt = f"""
#         Return ONLY valid JSON.
#         No explanation.
#         No markdown.
#         No text before or after JSON.

#         Format strictly:
#         {{
#           "accused_name": "string or Unknown",
#           "victim_name": "string or Unknown",
#           "incident_date": "string or Unknown",
#           "legal_sections": ["string"],
#           "brief_summary": "English summary"
#         }}

#         Text:
#         {text}
#         """

#         # NOTICE: We completely removed the `config=` block that was causing the 400 error!
#         response = client.models.generate_content(
#             model=model_id,
#             contents=prompt
#         )

#         if not response or not response.text:
#             print("❌ AI Debug: Empty response from Gemini")
#             return None

#         # Extract JSON block safely using Regex
#         json_match = re.search(r"\{.*\}", response.text, re.DOTALL)

#         if not json_match:
#             print(f"❌ AI Debug: No JSON found. Raw output: {response.text}")
#             return None

#         json_text = json_match.group()

#         # Parse it into a dictionary
#         try:
#             return json.loads(json_text)
#         except Exception as e:
#             print(f"❌ AI Debug: JSON loads failed: {e}. Raw Text: {json_text}")
#             return None

#     except Exception as e:
#         print(f"❌ AI Debug: API Error -> {str(e)}")
#         return None
import json
import re
from src.llm.client import call_llm_with_pdf # Import the updated client

def build_summary_prompt():
    return """
    Return ONLY valid JSON.
    No explanation.
    No markdown.
    No text before or after JSON.

    Format strictly:
    {
      "accused_name": "string or Unknown",
      "victim_name": "string or Unknown",
      "incident_date": "string or Unknown",
      "legal_sections": ["string"],
      "brief_summary": "English summary"
    }
    
    Extract this information from the provided document/text.
    """

def extract_summary(text_content: str = None, pdf_path: str = None):
    prompt = build_summary_prompt()

    try:
        # Call the unified LLM client supporting both text and PDFs
        response_text = call_llm_with_pdf(
            prompt=prompt,
            text_content=text_content,
            pdf_path=pdf_path
        )

        if not response_text:
            print("❌ AI Debug: Empty response from Gemini")
            return None

        # Extract JSON block safely using Regex
        json_match = re.search(r"\{.*\}", response_text, re.DOTALL)

        if not json_match:
            print(f"❌ AI Debug: No JSON found. Raw output: {response_text}")
            return None

        json_text = json_match.group()

        # Parse it into a dictionary
        try:
            return json.loads(json_text)
        except Exception as e:
            print(f"❌ AI Debug: JSON loads failed: {e}. Raw Text: {json_text}")
            return None

    except Exception as e:
        print(f"❌ AI Debug: API Error -> {str(e)}")
        return None