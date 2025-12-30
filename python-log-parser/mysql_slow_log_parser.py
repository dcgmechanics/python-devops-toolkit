import re

def parse_slow_log_robust(file_path, threshold=10.0):
    time_pattern = re.compile(r'# Query_time: (\d+\.\d+)')
    
    slow_queries = []
    
    current_time = None
    query_buffer = []

    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            
            # If we hit a new header line starting with #
            if line.startswith('#'):
                # 1. First, flush previous query if exists
                if current_time and query_buffer:
                    full_query = " ".join(query_buffer)
                    if current_time > threshold:
                        slow_queries.append((current_time, full_query))
                    
                    # Reset for next entry
                    query_buffer = []
                    current_time = None

                # 2. Check if this header line has the Time info
                match = time_pattern.search(line)
                if match:
                    current_time = float(match.group(1))
            
            else:
                # It's part of the SQL query (even if empty line or multi-line)
                if line:
                    query_buffer.append(line)

        # End of file: Flush the last query if it exists
        if current_time and query_buffer:
            full_query = " ".join(query_buffer)
            if current_time > threshold:
                slow_queries.append((current_time, full_query))

    return slow_queries

# Test run
results = parse_slow_log_robust("mysql_slow.log")
for time, sql in results:
    print(f"Time: {time}s | SQL: {sql}")