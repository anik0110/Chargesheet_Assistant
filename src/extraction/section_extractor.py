import re

def extract_legal_sections(text):
    """
    Uses Regex to find legal sections like 'IPC 302', 'Section 379', 'धारा 420', etc.
    """
    # Pattern to match: 
    # 1. Keywords: IPC, Section, Sec, धारा, u/s
    # 2. Followed by numbers (e.g., 302, 379/34)
    patterns = [
        r"(?:IPC|Section|Sec|धारा|u/s)\s*(\d+[A-Z]?(?:\/\d+)?)",
        r"(\d+)\s*(?:IPC|धारा)"
    ]
    
    found_sections = []
    
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for m in matches:
            # Format it cleanly as "IPC <number>"
            section = f"IPC {m}"
            if section not in found_sections:
                found_sections.append(section)
                
    return found_sections