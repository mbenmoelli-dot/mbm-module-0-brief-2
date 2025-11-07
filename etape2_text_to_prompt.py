from transformers import pipeline

def load_gpt2():
    return pipeline("text-generation", model="gpt2", max_length=80)

generator = load_gpt2()

def create_prompt(transcription):
    seed = f"Create a detailed creative image description based on: {transcription}\nDescription:"
    result = generator(seed, num_return_sequences=1)[0]["generated_text"]
    return result