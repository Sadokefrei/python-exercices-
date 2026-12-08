def convertir_note(texte):
    try:
        return float(texte.replace(",", "."))
    except ValueError:
        return None

def moyenne(valeurs):
    if not valeurs:
        return None
    return sum(valeurs) / len(valeurs)


def mention(note):
    if note >= 16:
        return "Très bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez bien"
    else:
        return "Aucune"