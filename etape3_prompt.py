from transformers import pipeline

generator = pipeline("text-generation", model="gpt2", max_length=80)

def generate_prompt_from_english(text_en):
    seed = f"Create a detailed and artistic image description based on: {text_en}\nDescription:"
    prompt = generator(seed, num_return_sequences=1)[0]["generated_text"]
    return prompt