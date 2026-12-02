
from ACO import ACO
from matrice import charger_instance_lop
from grasp import grasp
import matplotlib.pyplot as plt
import numpy as np


# ==========================================
# PARAMÈTRES
# ==========================================

M_1 = charger_instance_lop("instance_001.txt")
M_2 = charger_instance_lop("instance_002.txt")

import matplotlib.pyplot as plt

L = []

for i in range(1, 10):
    L.append([
        i,
        grasp(M_1, nb_iterations=i*2, recherche_locale="insertion")[1],
        grasp(M_1, nb_iterations=i*2, recherche_locale="echange")[1],
        grasp(M_1, nb_iterations=i*2, recherche_locale=None)[1]
    ])

print(L)

# Extraction des données
x = [ligne[0] for ligne in L]
insertion = [ligne[1] for ligne in L]
echange = [ligne[2] for ligne in L]
sans_recherche = [ligne[3] for ligne in L]

# Affichage
plt.figure(figsize=(10, 6))

plt.plot(x, insertion, marker='o', label="Recherche locale : insertion")
plt.plot(x, echange, marker='s', label="Recherche locale : échange")
plt.plot(x, sans_recherche, marker='^', label="Sans recherche locale")

plt.xlabel("Nombre d'itérations (×10)")
plt.ylabel("Score")
plt.title("Comparaison des méthodes de recherche locale dans GRASP")

plt.xticks(x)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.show()