import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Parlez...")
    audio = r.listen(source)

print("Audio capturé ✅")
try:
    text = r.recognize_google(audio, language="fr-FR")
    print("Transcription :", text)
except Exception as e:
    print("Erreur :", e)