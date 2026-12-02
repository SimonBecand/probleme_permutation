import numpy as np
import random
from recherche_locale_insertion import recherche_local_insertion
from recherche_locale_permutation import echange
from score import score


def grasp(M_original,nb_iterations,recherche_locale=None):
    N=len(M_original)#taille de la matrice
    meilleur_score=-np.inf
    meilleur_pi=[np.nan for _ in range(N)]
    for loop in range(nb_iterations):
        amelioration=True
        pi=random.sample(range(1, N+1), N)
        
        while amelioration:
            amelioration=False
            if recherche_locale=="insertion":
                pi,score=recherche_local_insertion(pi,M_original)
            elif recherche_locale == "echange":
                pi,score=echange(pi,M_original)
            elif recherche_locale == "both":
                pi1,score1=recherche_local_insertion(pi,M_original)
                pi2,score2=echange(pi,M_original)
                if score1>=score2:
                    pi,score=pi1,score1
                else:
                    pi,score=pi2,score2

            else:
                score=score(pi,M_original)
            
            if meilleur_score<score:
                meilleur_score=score
                meilleur_pi=pi
                amelioration=True
        
    return meilleur_pi,meilleur_score
        
        
