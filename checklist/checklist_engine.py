def run_checklist(structured_data, raw_text, crime_key, checklist_data):

    results = []

    required_items = checklist_data[crime_key]["required_items"]

    for item in required_items:
        if item.lower() in raw_text.lower():
            results.append({
                "item": item,
                "status": "PRESENT",
                "detail": "Detected in text"
            })
        else:
            results.append({
                "item": item,
                "status": "MISSING",
                "detail": ""
            })

    return results