
def check_missing_items(summary, crime_type, checklists):

    if crime_type == "UNKNOWN":
        return []

    required_items = checklists[crime_type]["required_items"]
    results = []

    combined_text = str(summary).lower()

    for item in required_items:
        if item.lower() in combined_text:
            results.append({
                "item": item,
                "status": "PRESENT"
            })
        else:
            results.append({
                "item": item,
                "status": "MISSING"
            })

    return results