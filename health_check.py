import requests
import time
import sys

print("Checking server health...")
for i in range(10):
    try:
        response = requests.get("http://127.0.0.1:8082/")
        if response.status_code == 200:
            print("Server is UP and responding!")
            sys.exit(0)
    except requests.exceptions.ConnectionError:
        print(f"Attempt {i+1}: Server not ready yet...")
        time.sleep(2)

print("Server failed to respond after 20 seconds.")
sys.exit(1)
