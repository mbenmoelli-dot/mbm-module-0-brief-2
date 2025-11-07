import speech_recognition as sr
import numpy as np
import librosa
from transformers import Wav2Vec2Processor, Wav2Vec2ForCTC
import torch

# ✅ Charger une seule fois
processor = Wav2Vec2Processor.from_pretrained("jonatasgrosman/wav2vec2-large-xlsr-53-french")
model = Wav2Vec2ForCTC.from_pretrained("jonatasgrosman/wav2vec2-large-xlsr-53-french")

def transcribe_from_microphone():
    r = sr.Recognizer()

    with sr.Microphone(sample_rate=16000) as source:
        print("Parlez...")
        audio = r.listen(source)

    audio_data = np.frombuffer(audio.get_raw_data(), dtype=np.int16).astype(np.float32)

    # ✅ Normalisation
    audio_data = audio_data / np.iinfo(np.int16).max

    # ✅ Sécurité : trim silence
    audio_data, _ = librosa.effects.trim(audio_data)

    # ✅ Passage dans Wav2Vec2
    inputs = processor(audio_data, sampling_rate=16000, return_tensors="pt", padding=True)

    with torch.no_grad():
        logits = model(inputs.input_values).logits

    pred_ids = torch.argmax(logits, dim=-1)
    transcription = processor.decode(pred_ids[0])

    return transcription.lower()