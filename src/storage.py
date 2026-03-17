import json 
import os 
# This file manages file operations. 

DATA_DIR= os.path.join(os.path.dirname(__file__), "..", "data") 
DATA_FILE=os.path.join(DATA_DIR, "expenses.json") 

def ensure_data_file_exists() -> None:  # if they don't exist.
    """Create data folder and empty JSON file if missing.""" 
    os.makedirs(DATA_DIR, exist_ok=True) # Create folder only if missing.

    if not os.path.exists(DATA_FILE): 
        with open(DATA_FILE, "w", encoding="utf-8") as f: 
            json.dump([], f)    # Create file , Creates an empty list in JSON [].
             

def load_expenses() -> list[dict]:  # opens JSON file, reads expenses, returns them as a list
    """Load expenses list from JSON file.""" 
    ensure_data_file_exists() 
    try:
        with open(DATA_FILE,"r", encoding="utf-8") as f: # r = read mode.
            return json.load(f) # Load JSON, This converts JSON → Python list. [{expense1},{expense2}] 
    except json.JSONDecodeError:
        return []
    # Now if the JSON file is empty or corrupted, the program will not crash. 
    
def save_expenses(expenses:list[dict]) -> None: # Save expenses list to file.
    """Save expenses list to JSON file."""   
    ensure_data_file_exists() 

    with open(DATA_FILE,"w", encoding="utf-8") as f: # w = write mode.
        json.dump(expenses, f, indent=2)  # Save JSON: indent=2 makes file readable. [{"date": "2026-03-02","amount": 120}] 
        