import random
from recherche_locale_insertion import recherche_local_insertion
from recherche_locale_permutation import echange
import score as sc


def grasp(M_original,nb_iterations,recherche_locale=None):
    N=len(M_original)#taille de la matrice
    for loop in range(nb_iterations):
        amelioration=True
        pi=random.sample(range(1,N+1), N)
        
        
        while amelioration:
            print(pi)
            print(sc.score(pi,M_original))
            amelioration=False
            if recherche_locale=="insertion":
                pi,delta=recherche_local_insertion(pi,M_original)
            elif recherche_locale == "echange":
                pi,delta=echange(pi,M_original)
            elif recherche_locale == "both":
                pi1,delta1=recherche_local_insertion(pi,M_original)
                pi2,delta2=echange(pi,M_original)
                if delta1>=delta2:
                    pi,delta=pi1,delta1
                else:
                    pi,delta=pi2,delta2

            else:
                delta=0
            
            if 0<delta:
                amelioration=True

    print(pi)
    print(M_original)
    meilleur_score=sc.score(pi,M_original)
    return pi,meilleur_score