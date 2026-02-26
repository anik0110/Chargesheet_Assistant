import json
import os

def load_checklists():
    """
    Loads the crime requirements and sections from the checklist.json file.
    """
    # Get the path relative to this file to avoid 'File Not Found' errors
    base_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    json_path = os.path.join(base_path, 'checklist.json')
    
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading checklist.json: {e}")
        return {}