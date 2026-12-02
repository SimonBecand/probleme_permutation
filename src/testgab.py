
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

#print(grasp(M_1, nb_iterations=10, recherche_locale="insertion"))
print("ACO:")
print(ACO(M_2, n_fourmis=10, n_iterations=100, alpha=0.5, betha=0.5, gamma=0.5, recherche_locale="insertion"))