
import numpy as np
from donnees import prix_fcfa

# Taux de conversion
taux = 655.957

# Conversion de tous les prix en euros
prix_euros = np.round(prix_fcfa / taux, 2)

# Affichage des résultats
print("========== CONVERSION FCFA EN EUROS ==========")

print("\nPrix en FCFA :")
print(prix_fcfa)

print("\nPrix en Euros :")
print(prix_euros)

print("\n========== DETAIL DES CONVERSIONS ==========")

print("Nombre total de produits :", len(prix_fcfa))

print("Prix minimum en FCFA :", np.min(prix_fcfa))
print("Prix maximum en FCFA :", np.max(prix_fcfa))
print("Prix moyen en FCFA :", np.mean(prix_fcfa))

print("\nPrix minimum en Euros :", np.min(prix_euros))
print("Prix maximum en Euros :", np.max(prix_euros))
print("Prix moyen en Euros :", np.round(np.mean(prix_euros), 2))

print("\nSomme totale en FCFA :", np.sum(prix_fcfa))
print("Somme totale en Euros :", np.round(np.sum(prix_euros), 2))

print("\n========== FIN DU PROGRAMME ==========")


# Conversion FCFA en Euros
prix_euros = np.round(prix_fcfa / 655.957, 2)

print("Prix en FCFA :", prix_fcfa)
print("Prix en Euros :", prix_euros)
