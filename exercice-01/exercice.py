produit = "Clavier"
prix_texte = "19.90"
prix_ht = float(prix_texte)
quantite = 3
taux_tva = 0.2
total_ht = prix_ht * quantite
total_ttc = total_ht * (1 + taux_tva)
print(f"{quantite} x {produit} : {total_ttc:.2f} euros TTC")