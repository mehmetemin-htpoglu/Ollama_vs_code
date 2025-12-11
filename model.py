import os
import requests
import sys

# Ortam değişkeninden API key al
API_KEY = os.getenv("OLLAMA_API_KEY")
if not API_KEY:
    print("HATA: OLLAMA_API_KEY ayarlanmamış.")
    sys.exit(1)

url = "https://ollama.com/api/tags"   # Cloud model listesi için
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Accept": "application/json"
}

print("Modeller alınıyor...\n")

response = requests.get(url, headers=headers)

# Hata kontrolü
if response.status_code != 200:
    print("İstek hatası:", response.status_code)
    print(response.text)
    sys.exit(1)

data = response.json()

print("=== HAM JSON ÇIKTISI ===")
print(data)
print("=========================")