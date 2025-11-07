from spellchecker import SpellChecker

spell = SpellChecker(language="fr")

def correct_french_text(text: str) -> str:
    words = text.split()
    corrected = []

    for w in words:
        if not w or w.strip() == "":
            continue

        # exceptions (on ne touche pas)
        if w.lower() in ["à", "a", "il", "fait", "tres", "très", "paris"]:
            corrected.append(w)
            continue

        # correction
        c = spell.correction(w)

        # ✅ sécurité anti-None
        if c is None:
            c = w

        corrected.append(c)

    return " ".join(corrected)