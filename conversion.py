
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


print("\n========== ECART DES PRIX ==========")


print("\n========== REPARTITION DES PRIX ==========")


#Ajout de la repartition des prix
print("Nombre de prix supérieurs à 10 000 FCFA :", np.sum(prix_fcfa > 10000))
print("Nombre de prix inférieurs ou égaux à 10 000 FCFA :", np.sum(prix_fcfa <= 10000))
#Ajout du calcul des ecarts de prix
print("Ecart maximum et minimum en FCFA :", np.max(prix_fcfa) - np.min(prix_fcfa))
print("Ecart maximum et minimum en Euros :", np.round(np.max(prix_euros) - np.min(prix_euros), 2))

#Ajout des statistiques avancees
print("\n========== ANALYSE STATISTIQUE ==========")

print("Mediane des prix en FCFA :", np.median(prix_fcfa))
print("Mediane des prix en Euros :", np.median(prix_euros))

print("Ecart-type en FCFA :", np.round(np.std(prix_fcfa), 2))
print("Ecart-type en Euros :", np.round(np.std(prix_euros), 2))

#Ajout du classement des prix
print("\n========== CLASSEMENT DES PRIX ==========")

print("Prix en FCFA classes par ordre croissant :")
print(np.sort(prix_fcfa))

print("Prix en Euros classes par ordre croissant :")
print(np.sort(prix_euros))

print("\nNombre de prix differents :", len(np.unique(prix_fcfa)))

#