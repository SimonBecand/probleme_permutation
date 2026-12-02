from ACO import ACO
from matrice import charger_instance_lop
from recherche_locale_insertion import recherche_local_insertion
from recherche_locale_permutation import echange
from grasp import grasp
import matplotlib.pyplot as plt
from matrice import charger_instance_lop

M_1= charger_instance_lop("instance_001.txt")
M_2 =charger_instance_lop("instance_002.txt")




liste_instance=[M_1,M_2]



numero_matrice=[]
ACO_liste=[]
Grasp_insertion=[]
Grasp_permutation=[]
i=0
for matrice in liste_instance:
    numero_matrice.append(0)
    ACO_liste.append(ACO(M_original=matrice,n_fourmis=100,n_iterations=50,alpha=0.5,betha=0.5,gamma=0.5,recherche_locale=None)(1))
    Grasp_insertion.append(grasp(M_original=matrice,nb_iterations=1000,recherche_locale="insertion"))
    Grasp_permutation.append(grasp(M_original=matrice,nb_iterations=1000,recherche_locale="echange"))



plt.plot(numero_matrice, ACO_liste, label="Liste 1")
plt.plot(numero_matrice, Grasp_insertion, label="Liste 2")

plt.xlabel("x")
plt.ylabel("Valeur")
plt.legend()
plt.grid()

plt.show()



