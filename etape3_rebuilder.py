def rebuild_french_sentence(text: str) -> str:
    t = text.lower().strip()

    # Cas météo
    if "mauvais" in t:
        if "paris" in t:
            return "Il fait très mauvais à Paris"
        return "Il fait très mauvais aujourd'hui"

    if "beau" in t:
        if "paris" in t:
            return "Il fait très beau à Paris"
        return "Il fait très beau aujourd'hui"

    if "pluie" in t or "pleut" in t:
        if "paris" in t:
            return "Il pleut actuellement à Paris"
        return "Il pleut actuellement"

    if "soleil" in t:
        if "paris" in t:
            return "Il y a du soleil à Paris"
        return "Il y a du soleil"

    # Cas minimal : remettre un sujet + verbe
    if "paris" in t:
        return f"À Paris, {t}"

    # par défaut
    return text.capitalize()