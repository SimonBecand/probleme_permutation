def recherche_local_insertion(Pi, M):
    n = len(Pi)
    meilleur_delta = 0
    meilleur_i = None
    meilleur_j = None

    for i in range(n):
        for j in range(n):
            if i == j:
                continue

            if i < j:
                delta = 0
                for k in range(i + 1, j + 1):
                    delta += M[Pi[k]-1][Pi[i]-1] - M[Pi[i]-1][Pi[k]-1]
            else:  # i > j
                delta = 0
                for k in range(j, i):
                    delta += M[Pi[i]-1][Pi[k]-1] - M[Pi[k]-1][Pi[i]-1]

            if delta > meilleur_delta:
                meilleur_delta = delta
                meilleur_i = i
                meilleur_j = j

    nouveau_Pi = list(Pi)
    if meilleur_i is not None and meilleur_j is not None:
        elem = nouveau_Pi.pop(meilleur_i)
        nouveau_Pi.insert(meilleur_j, elem)

    return nouveau_Pi, meilleur_delta


if __name__ == "__main__":
    M = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]
    Pi = [1, 2, 3,4]
    nouveau_Pi, meilleur_delta = recherche_local_insertion(Pi, M)
    print("Nouvelle permutation :", nouveau_Pi)
    print("Meilleur delta :", meilleur_delta)