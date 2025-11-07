import speech_recognition as sr
import numpy as np
import torch
from transformers import Wav2Vec2Processor, Wav2Vec2ForCTC
from scipy.signal import resample

print("✅ Chargement du modèle français...")
processor = Wav2Vec2Processor.from_pretrained("jonatasgrosman/wav2vec2-large-xlsr-53-french")
model = Wav2Vec2ForCTC.from_pretrained("jonatasgrosman/wav2vec2-large-xlsr-53-french")

r = sr.Recognizer()

with sr.Microphone() as source:
    print("🎤 Parlez (de près, clairement)...")
    r.adjust_for_ambient_noise(source)   # ✅ supprime bruit ambiant
    audio = r.listen(source)

print("✅ Audio capturé, traitement...")

# Conversion brute
raw = np.frombuffer(audio.get_raw_data(), np.int16).astype(np.float32)

# ✅ Normalisation entre -1 et 1
raw = raw / np.max(np.abs(raw))

# ✅ Conversion en 16000 Hz (obligatoire)
target_rate = 16000
orig_rate = audio.sample_rate
duration = raw.shape[0] / orig_rate
num_samples = int(duration * target_rate)
wav = resample(raw, num_samples)

# ✅ Envoi au modèle
inputs = processor(wav, sampling_rate=16000, return_tensors="pt", padding="longest")

with torch.no_grad():
    logits = model(inputs.input_values).logits

pred = torch.argmax(logits, dim=-1)
text = processor.batch_decode(pred)[0]

print("✅ Transcription (FR) :", text)