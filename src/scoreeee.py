import numpy as np

def scoree(Pi, M):
    # 1. On convertit Pi (numéroté de 1 à n) en indices NumPy (0 à n-1)
    idx = np.asarray(Pi, dtype=int) - 1
    
    # 2. On réordonne les lignes et colonnes de M en une seule opération C (np.ix_)
    M_permut = M[np.ix_(idx, idx)]
    
    # 3. On somme le triangle supérieur strict (k=1 exclut la diagonale)
    return int(np.sum(np.triu(M_permut, k=1)))