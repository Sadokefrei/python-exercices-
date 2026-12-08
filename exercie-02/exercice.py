temperature = 31

if temperature < 0:
    categorie = "gel"
elif temperature < 15:
    categorie = "froid"
elif temperature < 25:
    categorie = "doux"
else:
    categorie = "chaud"

print(f"{temperature} °C : {categorie}")
annee = 2000

if annee % 400 == 0 or (annee % 4 == 0 and annee % 100 != 0):
    print(f"{annee} : bissextile")
else:
    print(f"{annee} : non bissextile")