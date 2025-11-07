import requests

HF_TOKEN = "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"

MODEL_ID = "Helsinki-NLP/opus-mt-fr-en"
API_URL = f"https://router.huggingface.co/hf-inference/models/{MODEL_ID}"

HEADERS = {
    "Authorization": f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json",
    "X-Wait-For-Model": "true"
}

def translate_fr_en(text: str) -> str:

    print("\n=== TRADUCTION : TEXTE RECU =", text)

    payload = {"inputs": text}

    response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=60)

    print("Status HTTP:", response.status_code)
    print("Texte brut retourné :", response.text[:200])

    # Parse JSON
    try:
        data = response.json()
        print("DEBUG HF RAW :", data)
    except:
        print("❌ Impossible de parser la réponse JSON.")
        return text

    # ✅ Vérifier le champ "translation_text"
    try:
        result = data[0]["translation_text"]
        print("✅ Traduction trouvée :", result)
        return result.strip()
    except:
        print("❌ Pas de traduction trouvée, fallback.")
        return text