def detect_language_block(text: str):
    hindi_chars = sum(1 for c in text if '\u0900' <= c <= '\u097F')
    if hindi_chars > len(text) * 0.3:
        return "HINDI"
    return "MIXED"