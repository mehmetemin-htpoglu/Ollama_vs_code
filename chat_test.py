import os
import requests
import sys

# API key’i al
API_KEY = os.getenv("OLLAMA_API_KEY")
if not API_KEY:
    print("HATA: OLLAMA_API_KEY ayarlanmamış.")
    sys.exit(1)

# Kullanılabilir modeller
available_models = [
    "ministral-3:3b",
    "deepseek-v3.2",
    "deepseek-v3.1:671b",
    "cogito-2.1:671b",
    "glm-4.6"
]

print("Kullanılabilir modeller:")
for i, model in enumerate(available_models):
    print(f"{i+1}. {model}")

# Kullanıcı model seçimi
choice = input("Hangi modeli kullanmak istersiniz? (Numara ile): ")
try:
    choice_idx = int(choice) - 1
    if choice_idx < 0 or choice_idx >= len(available_models):
        raise ValueError
    model_selected = available_models[choice_idx]
except ValueError:
    print("Geçersiz seçim. Varsayılan model seçiliyor: ministral-3:3b")
    model_selected = "ministral-3:3b"

# Kullanıcı prompt’u
prompt = input("Promptunuzu yazın: ")

url = "https://ollama.com/api/chat"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

payload = {
    "model": model_selected,
    "messages": [
        {"role": "user", "content": prompt}
    ],
    "stream": False
}

print("\nİstek gönderiliyor...\n")
resp = requests.post(url, json=payload, headers=headers)

if resp.status_code != 200:
    print("HATA:", resp.status_code)
    print(resp.text)
    sys.exit(1)

res_json = resp.json()

print("\n=== MODEL CEVABI ===\n")

# YÖNTEM: Veriyi güvenli bir şekilde alalım
# Önce 'message' anahtarı var mı, sonra onun içinde 'content' var mı diye bakarız.
message_data = res_json.get("message", {})
content = message_data.get("content")

if content:
    print(content)
else:
    # Eğer yukarıdaki standart format yoksa, alternatif formatları veya hatayı basarız
    print("Beklenen formatta cevap bulunamadı. Ham JSON:")
    print(res_json)