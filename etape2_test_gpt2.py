from transformers import pipeline

print("✅ Chargement de GPT-2...")
generator = pipeline("text-generation", model="gpt2", max_length=60)

texte = input("👉 Entrez une phrase simple (ex : un chat sur la lune) : ")

prompt = generator(
    f"Create a detailed image description based on: {texte}\nImage description:",
    num_return_sequences=1,
    max_length=80
)[0]["generated_text"]

print("\n✅ Prompt généré :")
print(prompt)