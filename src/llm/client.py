import os
from google import genai

def call_llm_with_pdf(prompt: str, pdf_path: str = None, text_content: str = None) -> str:
    """
    Calls Gemini using either a direct PDF file (which processes text + images)
    or raw text if a PDF isn't provided.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")
        
    client = genai.Client(api_key=api_key)
    
    contents = [prompt]
    
    # If a PDF path is provided, upload it to Gemini so it reads text + images
    if pdf_path and os.path.exists(pdf_path):
        print(f"Uploading {pdf_path} to Gemini...")
        uploaded_file = client.files.upload(file=pdf_path)
        contents.append(uploaded_file)
    elif text_content:
        # Fallback to text if no PDF is provided
        contents.append(text_content)
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=contents,
    )

    return response.text