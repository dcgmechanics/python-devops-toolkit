### os & shutil: For filesystem navigation (cd, ls, disk usage)

import shutil

def check_disk_usage(threshold=80):
    try:
        # Get usage statistics
        total, used, free = shutil.disk_usage("/")
        
        # Calculate percentage
        percent_used = (used / total) * 100
        
        print(f"Disk Usage: {percent_used:.2f}%")
        
        if percent_used > threshold:
            print("CRITICAL: Disk space is running low!")
            return False
        return True
        
    except Exception as e:
        print(f"Error checking disk: {e}")

check_disk_usage()