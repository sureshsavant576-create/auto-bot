import subprocess
import sys

output = subprocess.check_output([sys.executable, "app.py"], text=True)

assert output.strip() == "suresh"

print("Test passed")