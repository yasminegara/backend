import requests
import json

url = "http://localhost:11434/api/generate" #ollama tourne par déefaut sur le port 11434

data = {
    "model": "llama3.2:3b",
    "prompt": "Write a Python function that checks if a number is prime."
}

response = requests.post(url, json=data, stream=True)

if response.status_code == 200: # si c'est 200 ca veut dire que ça fonctionne bien
    for line in response.iter_lines():
        if line:
            decoded_line = line.decode("utf-8")
            result = json.loads(decoded_line)
            if "response" in result:
                print(result["response"], end="", flush=True)
else:
    print(f"Request failed with status code {response.status_code}: {response.text}")
