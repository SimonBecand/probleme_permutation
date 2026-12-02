def echange(Pi, M):
    n = len(Pi)
    meilleur_delta = 0
    meilleur_i = None
    meilleur_j = None

    for i in range(n - 1):
        for j in range(i + 1, n):
            delta = M[Pi[j]-1][Pi[i]-1] - M[Pi[i]-1][Pi[j]-1]

            for k in range(i + 1, j):
                delta += (
                    M[Pi[j]-1][Pi[k]-1]
                    + M[Pi[k]-1][Pi[i]-1]
                    - M[Pi[i]-1][Pi[k]-1]
                    - M[Pi[k]-1][Pi[j]-1]
                )

            if delta > meilleur_delta:
                meilleur_delta = delta
                meilleur_i = i
                meilleur_j = j

    nouveau_Pi = list(Pi)
    if meilleur_i is not None and meilleur_j is not None:
        nouveau_Pi[meilleur_i], nouveau_Pi[meilleur_j] = (
            nouveau_Pi[meilleur_j],
            nouveau_Pi[meilleur_i],
        )

    return nouveau_Pi, meilleur_delta


if __name__ == "__main__":
    M = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]
    Pi = [1,2,3,4]
    nouveau_Pi, meilleur_delta = echange(Pi, M)
    print("Nouvelle permutation :", nouveau_Pi)
    print("Meilleur delta :", meilleur_delta)