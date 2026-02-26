def semantic_check(text, required_items):
    # Simple demo logic: Check if keywords from the requirements exist in the text
    results = []
    for item in required_items:
        found = any(word in text.lower() for word in item.lower().split()[:2])
        results.append({"Requirement": item, "Status": "✅ Found" if found else "❌ Missing"})
    return results