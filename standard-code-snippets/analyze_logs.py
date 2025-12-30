import json
from collections import defaultdict

def analyze_logs(file_path):
    error_counts = defaultdict(int)
    
    try:
        # Use 'with' for safe file handling
        with open(file_path, 'r') as f:
            # Iterate line by line (Memory Efficient for large files)
            for line in f:
                try:
                    log_entry = json.loads(line)
                    if log_entry.get('level') == 'ERROR':
                        service = log_entry.get('service_name', 'unknown')
                        error_counts[service] += 1
                except json.JSONDecodeError:
                    continue # Skip bad lines
                    
        return dict(error_counts)
    except FileNotFoundError:
        print("File not found.")
        return {}

# Usage
# print(analyze_logs('app.log'))