# Méthode Merge sort : version séquentielle

import math, random, time
from operator import length_hint
from array import array
import multiprocessing as mp


def fusion(tableau,d1,f1,d2,f2):
    l=[]
    ind1,ind2=d1,d2
    while ind1<=f1 and ind2<=f2:
        if tableau[ind1]<tableau[ind2]:
            l.append(tableau[ind1])
            ind1+=1
        else:
            l.append(tableau[ind2])
            ind2+=1
    l+=tableau[ind1:f1+1]+tableau[ind2:f2+1]
    tableau[d1:f2+1]=l
        

def tri_fusion(tableau,deb,fin):
    if len(tableau[deb:fin+1])<=1:
        return
    pid=-1
    mid=(fin-deb)//2
    if nb_proc.value < max_proc: # On crée les processus et on les fait travailler
        pid=mp.Process(target=tri_fusion, args=(tableau,deb,deb+mid))
        pid.start()
        nb_proc.value += 1
    else:
        tri_fusion(tableau,deb,deb+mid)
    tri_fusion(tableau,deb+mid+1,fin)
    if pid!=-1:
        pid.join()
    fusion(tableau,deb,deb+mid,deb+mid+1,fin)
    
    

def version_de_base(N):
    tableau[:] = list([random.randint(0, 2 * N) for _ in range(N)]) 
    start=time.time()
    # print("Tab : ", tableau[:])
    tri_fusion(tableau,0,len(tableau)-1)
    # print("Tab : ", tableau[:])
    end=time.time()
    print("Le temps avec 8 Process = %f pour un tableau de %d éléments " % ((end-start)*1000, N))
    
    print("Vérifions que le tri est correct --> ", end='')
    try :
        assert(all([(tableau[i] <= tableau[i+1]) for i in range(N-1)]))
        print("Le tri est OK !")
    except : print(" Le tri n'a pas marché !")

if __name__ == "__main__" :
    nb_proc=mp.Value('d', 0)
    max_proc= 1
    N=100000
    tableau = mp.Array('i', range(N))
    version_de_base(N)