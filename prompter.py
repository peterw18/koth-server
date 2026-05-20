import requests
import time
import random
import json

URL = "http://192.168.0.250:5000/get"

def query_server():
    while True:
        try:
            response = requests.get(URL)
            if response.status_code == 200:
                print(f"File Content:\n{response.text}")
                scores[response.text] = scores.get(response.text, 0) + 1
            else:
                print(f"Failed to retrieve file. Status code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Connection error: {e}")
        
        with open('scores.txt', 'w') as f:
            f.write(json.dumps(scores))

        time.sleep(random.randint(270, 330))

if __name__ == "__main__":
    scores = {}
    query_server()