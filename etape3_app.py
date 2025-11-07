import streamlit as st
from etape3_stt import transcribe_from_microphone
from etape3_corrector import correct_french_text
from etape3_rebuilder import rebuild_french_sentence
from etape3_translate import translate_fr_en
from etape3_prompt import generate_prompt_from_english
from huggingface_hub import InferenceClient

HF_TOKEN = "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"

# ✅ Client Stable Diffusion XL
client = InferenceClient(
    model="stabilityai/stable-diffusion-xl-base-1.0",
    token=HF_TOKEN
)

# ---------------------------------------------------------
# 🎨 INTERFACE STREAMLIT
# ---------------------------------------------------------

st.title("🎤 IA : Voix → Correction → Traduction → Prompt → Image")
st.write("Parlez en français : je transcris, corrige, reconstruis, traduis, génère un prompt, puis crée une image 🎨")

if st.button("🎤 Enregistrer ma voix maintenant"):

    # ---------------------------------------------------------
    # 1) 🎤 TRANSCRIPTION FR (brute)
    # ---------------------------------------------------------
    st.write("🎙️ **Écoute en cours… Parlez !**")
    text_fr_raw = transcribe_from_microphone()
    st.success(f"✅ Transcription FR (brute) : **{text_fr_raw}**")

    # ---------------------------------------------------------
    # 2) ✏️ CORRECTION ORTHOGRAPHIQUE
    # ---------------------------------------------------------
    text_fr_corrected = correct_french_text(text_fr_raw)
    st.warning(f"✏️ Correction FR : **{text_fr_corrected}**")

    # ---------------------------------------------------------
    # 3) 🧠 RECONSTRUCTION DE PHRASE
    # ---------------------------------------------------------
    text_fr = rebuild_french_sentence(text_fr_corrected)
    st.info(f"🧠 Phrase reconstruite : **{text_fr}**")

    # ---------------------------------------------------------
    # 4) 🌍 TRADUCTION FR → EN
    # ---------------------------------------------------------
    st.write("🔁 Traduction en anglais…")
    text_en = translate_fr_en(text_fr)
    st.success(f"🔁 Traduction EN : **{text_en}**")

    # ---------------------------------------------------------
    # 5) 🤖 GPT-2 : GÉNÉRATION DU PROMPT
    # ---------------------------------------------------------
    st.write("📜 Génération du prompt GPT-2…")
    prompt = generate_prompt_from_english(text_en)
    st.warning(f"📜 Prompt généré :\n\n{prompt}")

    # ---------------------------------------------------------
    # 6) 🎨 STABLE DIFFUSION XL : IMAGE
    # ---------------------------------------------------------
    st.write("🎨 Génération de l'image… Merci de patienter quelques secondes…")

    image = client.text_to_image(prompt, height=1024, width=1024)

    st.image(image, caption="🖼️ Image générée par Stable Diffusion XL", width=512)
    st.success("✅ Image générée avec succès !")