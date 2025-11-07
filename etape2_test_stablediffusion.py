from huggingface_hub import InferenceClient
from PIL import Image

# Mets ta clé ici
HF_TOKEN = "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"

client = InferenceClient(
    model="stabilityai/stable-diffusion-xl-base-1.0",
    token=HF_TOKEN
)

prompt = input("👉 Entrez votre prompt : ")

print("✅ Génération de l'image... (quelques secondes)")

# ✅ L'API renvoie déjà un objet PIL.Image
image = client.text_to_image(
    prompt,
    height=1024,
    width=1024
)

# ✅ Sauvegarde directe
image.save("etape2_result.png")

print("✅ Image générée → etape2_result.png")