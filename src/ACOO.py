import random
import numpy as np

from matrice import charger_instance_lop
from recherche_locale_insertion import recherche_local_insertion
from recherche_locale_permutation import echange
from scoreeee import scoree

random.seed(42)


def glouton(M):
    """
    Calcule le score heuristique normalisé (somme ligne - somme colonne)
    de chaque élément encore disponible (identifié par la diagonale de M).
    """
    ids = M.diagonal().astype(int)
    # Les éléments diagonaux (numéros de colonnes) s'annulent dans la soustraction
    diffs = M.sum(axis=1) - M.sum(axis=0)

    min_val = diffs.min()
    max_val = diffs.max()

    if max_val == min_val:
        norm = np.ones_like(diffs, dtype=float)
    else:
        # + 0.01 évite qu'un candidat ait un poids nul (0**beta = 0)
        norm = ((diffs - min_val) / (max_val - min_val)) + 0.01

    return dict(zip(ids.tolist(), norm.tolist()))


def score_pheromones(Copie_P):
    """
    Calcule le score normalisé de phéromones pour chaque candidat encore disponible.
    """
    ids = Copie_P.diagonal().astype(int)
    # Somme de chaque ligne moins l'élément diagonal (qui stocke l'ID de colonne)
    sommes_lignes = Copie_P.sum(axis=1) - ids
    score_tot = sommes_lignes.sum()

    if score_tot == 0:
        norm = np.full(len(Copie_P), 1.0 / len(Copie_P))
    else:
        norm = (sommes_lignes / score_tot) + 0.01

    return dict(zip(ids.tolist(), norm.tolist()))


def modification_apres_choix(M, copyP, c):
    """
    Supprime la ligne et la colonne associées au candidat c choisi dans M et copyP.
    """
    idx_M = np.where(M.diagonal() == c)[0][0]
    M = np.delete(np.delete(M, idx_M, axis=0), idx_M, axis=1)

    idx_P = np.where(copyP.diagonal() == c)[0][0]
    copyP = np.delete(np.delete(copyP, idx_P, axis=0), idx_P, axis=1)

    return M, copyP


def choix_prochaine_colonne(M, P, alpha, beta):
    """
    Sélectionne la prochaine colonne par tirage pondéré (roulette)
    en combinant phéromones (alpha) et heuristique gloutonne (beta).
    """
    score_eta = glouton(M)
    score_tau = score_pheromones(P)

    candidats = list(score_eta.keys())

    if len(candidats) == 1:
        return candidats[0]

    poids = [
        (score_tau[c] ** alpha) * (score_eta[c] ** beta)
        for c in candidats
    ]

    if sum(poids) <= 0:
        return random.choice(candidats)

    return random.choices(candidats, weights=poids, k=1)[0]


def ajout_pheromones(liste_pi, P, gamma, M, recherche_locale=None):
    """
    Applique l'évaporation (gamma), trouve la meilleure fourmi, applique la recherche
    locale dessus si demandée, puis met à jour la matrice de phéromones P.
    """
    # 1. Évaporation + plancher minimal pour éviter l'extinction complète des pistes
    P = np.maximum(gamma * P, 0.01)

    # 2. Évaluation de toutes les fourmis de la génération
    scores = [scoree(pi, M) for pi in liste_pi]
    idx_best = int(np.argmax(scores))
    meilleur_pi = liste_pi[idx_best]
    meilleur_score = scores[idx_best]

    # 3. Recherche locale appliquée UNIQUEMENT sur la meilleure fourmi (gain de temps massif)
    if recherche_locale == "insertion":
        meilleur_pi = recherche_local_insertion(meilleur_pi, M)[0]
        meilleur_score = scoree(meilleur_pi, M)
        liste_pi[idx_best] = meilleur_pi
        scores[idx_best] = meilleur_score
    elif recherche_locale == "echange":
        meilleur_pi = echange(meilleur_pi, M)[0]
        meilleur_score = scoree(meilleur_pi, M)
        liste_pi[idx_best] = meilleur_pi
        scores[idx_best] = meilleur_score

    # 4. Dépôt normalisé des phéromones (évite l'explosion numérique des valeurs de P)
    ref_score = meilleur_score if meilleur_score > 0 else 1.0
    n_fourmis = len(liste_pi)

    for pi, sc in zip(liste_pi, scores):
        depot = (sc / ref_score) / n_fourmis
        for i in range(len(pi)):
            for j in range(i + 1, len(pi)):
                P[pi[i] - 1, pi[j] - 1] += depot

    # 5. Maintien des identifiants sur la diagonale
    np.fill_diagonal(P, np.arange(1, len(P) + 1))

    return P, int(meilleur_score), [int(x) for x in meilleur_pi]


def ACO(M_original, n_fourmis, n_iterations, alpha, beta, gamma, recherche_locale=None):
    """
    Algorithme principal d'optimisation par colonie de fourmis pour le LOP.
    recherche_locale : None, "echange" ou "insertion"
    """
    n = len(M_original)
    M_avec_coeff = np.copy(M_original)
    np.fill_diagonal(M_avec_coeff, np.arange(1, n + 1))

    P = np.ones((n, n), dtype=float)
    np.fill_diagonal(P, np.arange(1, n + 1))

    score_max = -1
    best_Pi = []

    for _ in range(n_iterations):
        Pis = []

        for _ in range(n_fourmis):
            Pi = []
            copyP = np.copy(P)
            M = np.copy(M_avec_coeff)

            while len(Pi) < n:
                choix_colonne = choix_prochaine_colonne(M, copyP, alpha, beta)
                Pi.append(choix_colonne)
                M, copyP = modification_apres_choix(M, copyP, choix_colonne)

            Pis.append(Pi)

        P, score_gen, meilleure_fourmi = ajout_pheromones(
            Pis, P, gamma, M_original, recherche_locale=recherche_locale
        )

        if score_gen > score_max:
            score_max = score_gen
            best_Pi = meilleure_fourmi

    return best_Pi, score_max


if __name__ == "__main__":
    import time

    M_50 = charger_instance_lop("instance_050.txt", dossier="src/instances/groupe_A")

    debut = time.time()
    best_pi, best_score = ACO(
        M_50,
        n_fourmis=30,
        n_iterations=30,
        alpha=15,
        beta=10,
        gamma=0.2,
        recherche_locale="insertion",
    )
    duree = time.time() - debut

    print(f"Temps d'exécution : {duree:.2f} s")
    print("Meilleur score :", best_score)
    print("Meilleure permutation (1 à n) :", best_pi)