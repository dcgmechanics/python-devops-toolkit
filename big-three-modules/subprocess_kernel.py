### subprocess: The only correct way to run shell commands

import subprocess

def run_command(command):
    try:
        # shell=False is SAFER (prevents injection). Pass command as a list.
        # capture_output=True lets you get stdout/stderr.
        # text=True returns string instead of bytes.
        # check=True raises CalledProcessError if exit code != 0.
        
        result = subprocess.run(
            command, 
            shell=False, 
            capture_output=True, 
            text=True, 
            check=True
        )
        return result.stdout.strip()
        
    except subprocess.CalledProcessError as e:
        print(f"Command failed with exit code {e.returncode}")
        print(f"Error output: {e.stderr}")
        return None
    except FileNotFoundError:
        print(f"Command not found: {command[0]}")
        return None

# Usage Example: Get the Linux Kernel Version
output = run_command(["uname", "-r"])
if output:
    print(f"Kernel Version: {output}")