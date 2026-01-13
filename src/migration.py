import re
import json
import os
import uuid
from datetime import datetime

SOURCE_FILE = 'AI_Accounts.md'
DEST_FILE = 'data/accounts.json'

def parse_markdown(file_path):
    accounts = []
    
    # Read the file
    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f.readlines()]

    current_account = {}
    
    # Simple state machine or chunking
    # The format seems to be:
    # Service Name
    # UN: ...
    # PW: ...
    # Plan: ...
    # Price: ...
    # <Empty Line>
    
    # Let's iterate and build objects
    i = 0
    while i < len(lines):
        line = lines[i]
        
        if not line:
            # Empty line, skip
            i += 1
            continue
            
        # If we are here, it should be the start of a block (Service Name)
        service_name = line
        
        # Look ahead for details
        username = ""
        password = ""
        plan = ""
        price = ""
        
        # Advance to look for details until empty line or end of file
        i += 1
        while i < len(lines) and lines[i]:
            detail = lines[i]
            if detail.startswith("UN:"):
                username = detail[3:].strip()
            elif detail.startswith("PW:"):
                password = detail[3:].strip()
            elif detail.startswith("Plan:"):
                plan = detail[5:].strip()
            elif detail.startswith("Price:"):
                price = detail[6:].strip()
            i += 1
            
        # Create account object
        account = {
            "id": str(uuid.uuid4()),
            "service_name": service_name,
            "username": username,
            "password": password,
            "plan": plan,
            "price": price,
            "usage_logs": [], # Initialize empty usage logs
            "created_at": datetime.now().isoformat()
        }
        accounts.append(account)
        
    return accounts

def save_json(accounts, dest_path):
    data = {"accounts": accounts}
    with open(dest_path, 'w') as f:
        json.dump(data, f, indent=4)
    print(f"Successfully migrated {len(accounts)} accounts to {dest_path}")

if __name__ == "__main__":
    if not os.path.exists(SOURCE_FILE):
        print(f"Error: {SOURCE_FILE} not found.")
    else:
        accounts = parse_markdown(SOURCE_FILE)
        save_json(accounts, DEST_FILE)
