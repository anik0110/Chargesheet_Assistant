def classify_crime(combined_sections, checklists):
    """
    Matches detected legal sections against the typical sections 
    defined in the checklist.json.
    """
    # Convert sections to uppercase for consistent matching
    detected_set = {section.upper() for section in combined_sections}
    
    for crime_key, info in checklists.items():
        # Get typical sections from checklist.json (e.g., ["IPC 379", "IPC 380"])
        typical_sections = {s.upper() for s in info.get("typical_sections", [])}
        
        # If any detected section matches a typical section for this crime
        if detected_set.intersection(typical_sections):
            return crime_key
            
    return "UNKNOWN"