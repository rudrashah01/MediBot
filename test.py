import os
from dotenv import load_dotenv
from pathlib import Path
from euriai import EuriaiClient

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

api_key = os.getenv("MY_API_KEY")
base_url = os.getenv("BASE_URL")
import hashlib

print(
    "Key fingerprint:",
    hashlib.sha256(api_key.encode()).hexdigest()[:12]
)

print("API key loaded:", bool(api_key))
print("Base URL loaded:", bool(base_url))

client = EuriaiClient(
    api_key=api_key,
    model="gemini-2.5-flash"
)

response = client.generate_completion(
    prompt="Hello, how are you?"
)

print(response)