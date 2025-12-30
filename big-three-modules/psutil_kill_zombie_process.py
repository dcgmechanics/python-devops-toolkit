### psutil: Excellent for CPU/RAM/Process management

import psutil

def kill_process_by_name(proc_name):
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            if proc.info['name'] == proc_name:
                print(f"Killing {proc_name} (PID: {proc.info['pid']})")
                proc.kill()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

if __name__ == "__main__":
    kill_process_by_name("sleep")  # Try running 'sleep 100' in background first