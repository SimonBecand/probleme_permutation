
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

M = np.array([
    [0, 1, 2],
    [3, 0, 4],
    [5, 6, 0]
])

liste_instance = [M_1, M_2]

n_fourmis = 100
n_iterations = 50
nb_iterations_grasp = 1000


# ==========================================
# EXPÉRIMENTATIONS
# ==========================================

resultats = {
    "ACO": [],
    "GRASP - Insertion": [],
    "GRASP - Échange": []
}

noms_instances = []

for i, matrice in enumerate(liste_instance):

    nom = f"Instance {i+1}"
    noms_instances.append(nom)

    print(f"\nExpérimentation sur {nom}...")


    # ACO
    _, score_aco = ACO(
        M_original=matrice,
        n_fourmis=n_fourmis,
        n_iterations=n_iterations,
        alpha=0.5,
        betha=0.5,
        gamma=0.5,
        recherche_locale=None
    )

    # GRASP avec insertion
    _, score_insertion = grasp(
        M_original=matrice,
        nb_iterations=nb_iterations_grasp,
        recherche_locale="insertion"
    )

    # GRASP avec échange
    _, score_echange = grasp(
        M_original=matrice,
        nb_iterations=nb_iterations_grasp,
        recherche_locale="echange"
    )

    resultats["ACO"].append(score_aco)
    resultats["GRASP - Insertion"].append(score_insertion)
    resultats["GRASP - Échange"].append(score_echange)

    print(f"ACO                 : {score_aco}")
    print(f"GRASP - Insertion   : {score_insertion}")
    print(f"GRASP - Échange     : {score_echange}")


# ==========================================
# AFFICHAGE GRAPHIQUE
# ==========================================

x = np.arange(len(noms_instances))
largeur = 0.25

fig, ax = plt.subplots(figsize=(11, 6))

barres_aco = ax.bar(
    x - largeur,
    resultats["ACO"],
    largeur,
    label="ACO",
)

barres_insertion = ax.bar(
    x,
    resultats["GRASP - Insertion"],
    largeur,
    label="GRASP - Insertion",
)

barres_echange = ax.bar(
    x + largeur,
    resultats["GRASP - Échange"],
    largeur,
    label="GRASP - Échange",
)


# Affichage des valeurs au-dessus des barres
ax.bar_label(barres_aco, padding=3, fmt="%.1f")
ax.bar_label(barres_insertion, padding=3, fmt="%.1f")
ax.bar_label(barres_echange, padding=3, fmt="%.1f")


# Mise en forme
ax.set_title(
    "Comparaison des algorithmes de résolution",
    fontsize=15,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Instances", fontsize=12)
ax.set_ylabel("Score obtenu", fontsize=12)

ax.set_xticks(x)
ax.set_xticklabels(noms_instances)

ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.show()
