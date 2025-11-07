============================================================
             PROJET IA : Voix → Texte → Image
               Module 0 – Brief 2 (Projet complet)
============================================================

Ce projet illustre la création d'une mini-pipeline IA :
- Reconnaissance vocale (speech-to-text)
- Correction & structuration du texte
- Traduction français → anglais
- Génération d’un prompt artistique (GPT-2)
- Génération d’image (Stable Diffusion XL)
- Interface utilisateur Streamlit

Toutes les étapes sont testables individuellement grâce aux
fichiers fournis dans ce dossier.

============================================================
                    PRÉREQUIS & INSTALLATION
============================================================

1) Créer un environnement virtuel (Windows)
   --------------------------------------------------------
   py -m venv .venv

2) Activer l’environnement
   --------------------------------------------------------
   .\.venv\Scripts\activate

3) Installer les dépendances
   --------------------------------------------------------
   pip install -r requirements.txt

4) Ajouter votre token HuggingFace dans :
   - etape2_test_stablediffusion.py
   - etape3_app.py
   - etape3_translate.py

   Ligne à modifier :
   HF_TOKEN = "hf_votre_token_ici"

============================================================
                        ÉTAPE 1
              Reconnaissance Vocale (STT)
============================================================

Deux fichiers permettent de tester la reconnaissance vocale :

1) etape1testmicro.py
   --------------------------------------------------------
   Utilise Google Speech Recognition (simple)
   Test rapide :
       py etape1testmicro.py

2) etape1google.py
   --------------------------------------------------------
   Utilise Wav2Vec2 (modèle local FR)
   Demande plus de ressources, mais meilleure précision.
   Test :
       py etape1google.py

============================================================
                        ÉTAPE 2
       Génération de Prompt + Image Stable Diffusion
============================================================

1) Test GPT-2 (génération de prompt) :
   --------------------------------------------------------
   py etape2_test_gpt2.py

2) Test conversion texte → prompt :
   --------------------------------------------------------
   py etape2_test_prompt.py

3) Test Stable Diffusion XL (image) :
   --------------------------------------------------------
   py etape2_test_stablediffusion.py

   ⚠️ Image générée automatiquement dans :
       etape2_result.png

============================================================
                        ÉTAPE 3
     Pipeline complet : Voix → Texte → Prompt → Image
============================================================

Fichier principal :
------------------------------------------------------------
   etape3_app.py

Lancement :
------------------------------------------------------------
   streamlit run etape3_app.py

Fonctionnement :
------------------------------------------------------------
1) Vous parlez au micro
2) Le texte brut FR est transcrit
3) Correction orthographique
4) Reconstruction grammaticale
5) Traduction FR → EN via HuggingFace Inference
6) GPT-2 génère un prompt artistique
7) Stable Diffusion XL génère l’image finale
8) Image affichée dans l’interface

============================================================
              LISTE DES FICHIERS PAR ÉTAPE
============================================================

ÉTAPE 1 — STT
------------------------------------------------------------
- etape1testmicro.py
- etape1google.py

ÉTAPE 2 — Prompt & Image
------------------------------------------------------------
- etape2_test_gpt2.py
- etape2_test_prompt.py
- etape2_test_stablediffusion.py
- etape2_text_to_prompt.py
- etape2_result.png (image générée)

ÉTAPE 3 — Pipeline complet
------------------------------------------------------------
- etape3_app.py
- etape3_stt.py
- etape3_corrector.py
- etape3_rebuilder.py
- etape3_translate.py
- etape3_prompt.py

Autres
------------------------------------------------------------
- requirements.txt
- readme.txt

============================================================
                   TECHNOLOGIES UTILISÉES
============================================================

- Streamlit : Interface utilisateur
- SpeechRecognition : Reconnaissance vocale
- PyAudio : Microphone (entrée audio)
- Transformers / GPT-2 : Génération de texte
- HuggingFace Inference API : Traduction + Stable Diffusion
- Wav2Vec2 : Transcription avancée française
- Stable Diffusion XL : Génération d'images HD
- PIL (Pillow) : Gestion des images
- NumPy / SciPy : Audio & traitement

============================================================
                    FIN DU FICHIER README
============================================================
