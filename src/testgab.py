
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

#print(grasp(M_1, nb_iterations=100, recherche_locale="insertion"))
print("ACO:")
print(ACO(M_1, n_fourmis=20, n_iterations=30, alpha=10, betha=10, gamma=0.1, recherche_locale="insertion"))
