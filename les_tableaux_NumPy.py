import numpy as np

import numpy as np

# Création d'un tableau NumPy unidimensionnel
le_tableau = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20])

print(le_tableau)
print(type(le_tableau))

# Création d'un tableau NumPy bidimensionnel
mon_array_bidimensionnel = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]], dtype = float)

print(mon_array_bidimensionnel)
print(mon_array_bidimensionnel.dtype)

# Création d'un tableau NumPy rempli de zéros
mon_array_zeros = np.zeros((4, 6), dtype = int)

print(mon_array_zeros)
print(mon_array_zeros.dtype)

# Création d'un tableau NumPy rempli de uns
mon_array_ones = np.ones((4, 6), dtype = int)

print(mon_array_ones)
print(mon_array_ones.dtype)

# Création d'un tableau NumPy avec des valeurs aléatoires
mon_array_empty = np.empty((4, 6), dtype = int)

print(mon_array_empty)

# Chargement des données à partir d'un fichier CSV
mon_array = np.genfromtxt("datasets/athlete_events.csv", delimiter = ";", dtype = str)

print(mon_array)

# Sauvegarde des données dans un fichier CSV
np.savetxt("datasets/athlete2.csv", mon_array, delimiter = ";", fmt = "%s")

# Chargement des données à partir d'un fichier CSV (dtype structuré)
iris = np.genfromtxt(
    "datasets/iris.csv",
    delimiter=",",
    dtype=[('longueur_des_sépales', float), ('largeur_des_sépales', float), ('longueur_des_pétales', float), ('largeur_des_pétales', float), ('species', 'U20')],
    encoding="utf-8"
)

# Exemple : accès à la 2ème ligne, 2ème colonne (largeur_des_sépales)
iris[2]['largeur_des_sépales'] = 4

print(iris['largeur_des_sépales'])
print(iris[2]['largeur_des_sépales'])
print(iris['longueur_des_sépales'] < 2)
