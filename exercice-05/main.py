from outils import convertir_note, moyenne, mention

notes_brutes = ["12,5", "15", "abc", "9", "18,25"]
notes_valides = []

for texte in notes_brutes:
    note = convertir_note(texte)
    if note is not None:
        notes_valides.append(note)

notes_ignorees = len(notes_brutes) - len(notes_valides)
print(f"Notes ignorées : {notes_ignorees}")

moyenne_notes = moyenne(notes_valides)
if moyenne_notes is not None:
    print(f"Moyenne : {moyenne_notes:.2f}")
    print(f"Mention : {mention(moyenne_notes)}")