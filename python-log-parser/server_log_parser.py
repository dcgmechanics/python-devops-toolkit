import re
import sys
from collections import Counter

def parse_access_log(file_path):
    # Regex to capture Method, URL, and Status Code
    # Group 2 is the request string like "GET /api/v1/pay HTTP/1.1"
    # Group 3 is the status code like "500"
    log_pattern = re.compile(r'\"(\w+) (.*?) HTTP\/[12]\.\d\" (\d{3})')
    
    error_counter = Counter()

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                match = log_pattern.search(line)
                if match:
                    method, url, status = match.groups()
                    
                    # Logic: We only care about 500 errors
                    if status == '500':
                        # Clean the URL (remove query params for better grouping)
                        clean_url = url.split('?')[0]
                        error_counter[clean_url] += 1
                        
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

    return error_counter.most_common(5)

# --- Execution ---
if __name__ == "__main__":
    # In an interview, create a dummy file to test your code immediately
    top_errors = parse_access_log("server_access.log")
    
    print(f"{'Count':<10} {'URL'}")
    print("-" * 30)
    for url, count in top_errors:
        print(f"{count:<10} {url}")