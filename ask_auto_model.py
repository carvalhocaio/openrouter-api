import requests
from decouple import config

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"

api_key = config("OPENROUTER_API_KEY")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

payload = {
    "model": "openrouter/auto",
    "messages": [{"role": "user", "content": "Say hello in one sentence."}],
}

response = requests.post(OPENROUTER_API_URL, headers=headers, json=payload)
response.raise_for_status()
data = response.json()

print(f"Model: {data.get('model')}")
print(f"Response: {data['choices'][0]['message']['content']}")
