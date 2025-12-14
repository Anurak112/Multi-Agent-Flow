import requests
from langchain_community.llms import Ollama

print("1. Checking connection to Ollama server...")
try:
    r = requests.get("http://localhost:11434")
    print(f"   SUCCESS: Status {r.status_code}")
except Exception as e:
    print(f"   FAIL: {e}")

print("\n2. Checking Model List...")
try:
    r = requests.get("http://localhost:11434/api/tags")
    print(f"   Models: {r.json()}")
except Exception as e:
    print(f"   FAIL: {e}")

print("\n3. Testing LangChain Community Ollama...")
try:
    llm = Ollama(model="mistral", base_url="http://localhost:11434")
    res = llm.invoke("Say hello")
    print(f"   SUCCESS: {res}")
except Exception as e:
    print(f"   FAIL: {e}")
