# Méthode Merge sort : version séquentielle

import math, random, time
from array import array

#---------------------------------------------------------------------------------------------------------------------

def merge(left, right):
    tableau = array('i', [])  # tableau vide qui reçoit les résultats
    while len(left) > 0 and len(right) > 0:
        if left[0] < right[0]: tableau.append(left.pop(0))
        else: tableau.append(right.pop(0))

    tableau += left + right
    return tableau

def merge_sort(Tableau):
    length_Tableau = len(Tableau)
    if length_Tableau <= 1: return Tableau
    mid = length_Tableau // 2
    tab_left = Tableau[0:mid]
    tab_right = Tableau[mid:]
    tab_left = merge_sort(tab_left)
    tab_right = merge_sort(tab_right)
    return merge(tab_left, tab_right)

def version_de_base(N):
    Tab = array('i', [random.randint(0, 2 * N) for _ in range(N)]) 
    # print("Avant : ", Tab)
    start=time.time()
    Tab = merge_sort(Tab)
    end=time.time()
    # print("Après : ", Tab)
    print("Le temps avec 1 seul Process en version de base = %f pour un tableau de %d éléments " % ((end-start)*1000, N))
    
    print("Vérifions que le tri est correct --> ", end='')
    try :
        assert(all([(Tab[i] <= Tab[i+1]) for i in range(N-1)]))
        print("Le tri est OK !")
    except : print(" Le tri n'a pas marché !")

#---------------------------------------------------------------------------------------------------------------------

def merge_sur_place(tableau,d1,f1,d2,f2):
    l=[] # On crée une liste intermédiaire
    ind1,ind2=d1,d2 # On travaille avec des indices pour que ce soit plus compréhensible
    while ind1<=f1 and ind2<=f2: # On parcourt toute la liste
        if tableau[ind1]<tableau[ind2]: # On remplit la liste intermédiaire avec des éléments des deux sous-listes
            l.append(tableau[ind1])
            ind1+=1
        else:
            l.append(tableau[ind2])
            ind2+=1
    l+=tableau[ind1:f1+1]+tableau[ind2:f2+1] # On concatène les listes
    tableau[d1:f2+1]=l # La liste finale triée est remplacée par la liste intermédiaire
    return tableau

def merge_sort_sur_place(Tableau, debut, fin):
    if len(Tableau[debut:fin+1]) <= 1: # Si le tableau ne comporte qu'un élément ou rien, pas besoin de le trier
        return Tableau
    milieu = (fin - debut)//2 # On définit la milieu du tableau
    merge_sort_sur_place(Tableau, debut, debut + milieu) # On redécoupe la liste avec de nouveaux indices de début et de fin à gauche
    merge_sort_sur_place(Tableau, debut + milieu + 1, fin) # On redécoupe la liste avec de nouveaux indices de début et de fin à droite
    Tableau = merge_sur_place(Tableau, debut, debut + milieu, debut + milieu + 1, fin) #On fusionne les listes
    return Tableau

def tri_sur_place(N):
    Tab = list([random.randint(0, 2 * N) for _ in range(N)]) 
    # print("Avant : ", Tab)
    start=time.time()
    Tab = merge_sort_sur_place(Tab, 0, len(Tab)-1)
    end=time.time()
    # print("Après : ", Tab)
    print("Le temps avec 1 seul Process sur place = %f pour un tableau de %d éléments " % ((end-start)*1000, N))
    
    print("Vérifions que le tri est correct --> ", end='')
    try :
        assert(all([(Tab[i] <= Tab[i+1]) for i in range(N-1)]))
        print("Le tri est OK !")
    except : print(" Le tri n'a pas marché !")

#---------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__" :
    N = 100000
    tri_sur_place(N)
    version_de_base(N)