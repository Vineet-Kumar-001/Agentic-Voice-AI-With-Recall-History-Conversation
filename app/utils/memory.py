import csv
import os
from datetime import datetime

# Get the directory where THIS file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, 'conversation_history.csv')

def _init_csv():
    """Creates the CSV file with headers if it doesn't exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # UPDATED: Added 'timestamp' to the headers
            writer.writerow(['timestamp', 'user_id', 'role', 'content'])

def update_memory(user_id, role, content):
    """Appends a new message with a timestamp to the CSV file."""
    _init_csv()
    
    # 1. Get current date and time (Format: YYYY-MM-DD HH:MM:SS)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 2. Clean content (remove newlines so CSV doesn't break)
    clean_content = content.replace('\n', ' ').replace('\r', '')
    
    with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # UPDATED: Write the timestamp first
        writer.writerow([timestamp, user_id, role, clean_content])

def get_memory(user_id):
    """Reads the CSV and retrieves the last 10 messages."""
    _init_csv()
    user_messages = []
    
    try:
        with open(CSV_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row['user_id'] == user_id:
                    user_messages.append(row)
    except FileNotFoundError:
        return ""

    # Keep only the last 10 interactions
    recent_messages = user_messages[-10:]
    
    # We only send role & content to the AI (Time is for your logs only)
    return "\n".join([f"{msg['role']}: {msg['content']}" for msg in recent_messages])