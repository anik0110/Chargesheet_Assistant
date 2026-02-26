import re

def clean_text(text):
    """
    Standardizes the input text for better AI and Regex matching.
    """
    if not text:
        return ""
    
    # Remove extra whitespace and newlines
    text = re.sub(r'\s+', ' ', text)
    
    # Optional: Basic Hindi character normalization if needed
    # For a hackathon, keeping it simple is usually safer
    text = text.strip()
    
    return text