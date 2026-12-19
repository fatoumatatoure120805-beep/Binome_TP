import numpy as np

# Liste des prix des articles en FCFA
prix_fcfa = np.array([2500, 5000, 12000, 3500, 8000])

# Affichage des prix
print("Liste des prix en FCFA :", prix_fcfa)

# Calcul du nombre d'articles
nombre_articles = len(prix_fcfa)
print("Nombre d'articles :", nombre_articles)

# Calcul du montant total du panier
total_fcfa = np.sum(prix_fcfa)
print("Total du panier en FCFA :", total_fcfa)

# Calcul du prix moyen
moyenne_fcfa = np.mean(prix_fcfa)
print("Prix moyen des articles :", round(moyenne_fcfa, 2), "FCFA")

# Prix minimum et maximum
print("Prix minimum :", np.min(prix_fcfa), "FCFA")
print("Prix maximum :", np.max(prix_fcfa), "FCFA")

# Affichage du nombre d'articles
nombre_articles = len(prix_fcfa)
print("Nombre d'articles :", nombre_articles)

# Calcul du prix moyen
moyenne_fcfa = np.mean(prix_fcfa)
print("Prix moyen :", moyenne_fcfa, "FCFA")

# Affichage du prix minimum et maximum
prix_min = np.min(prix_fcfa)
prix_max = np.max(prix_fcfa)

print("Prix minimum :", prix_min, "FCFA")
print("Prix maximum :", prix_max, "FCFA")


# Calcul du nombre total des articles
total_articles = np.size(prix_fcfa)
print("Total des articles dans le panier :", total_articles)