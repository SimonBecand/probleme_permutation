
from ACO import ACO
from matrice import charger_instance_lop
from grasp import grasp
import matplotlib.pyplot as plt
import numpy as np
from ACO import ACO as aconul
from ACOO import ACO as acofort


# ==========================================
# PARAMÈTRES
# ==========================================

M_1 = charger_instance_lop("instance_001.txt")
M_2 = charger_instance_lop("instance_002.txt")


print(aconul(M_1, n_fourmis=10, n_iterations=10, alpha=1, betha=1, gamma=0.5, recherche_locale="both"))
print(acofort(M_1, n_fourmis=10, n_iterations=10, alpha=1, betha=1, gamma=0.5, recherche_locale="both"))

