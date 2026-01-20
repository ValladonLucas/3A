import random
import multiprocessing as mp
import time

def q_sort(Liste):
    if len(Liste) > 1:
        pivot = [Liste[0]]

        gauche = [x for x in Liste[1:] if x < Liste[0]] # Création du tableau de gauche
        gauche = mp.Array('i', gauche)
        
        tri_gauche=-1
        if nb_process.value < 8 : # Création des 8 processus que l'on utilise afin de yrier les parties gauches des tableaux
            tri_gauche = mp.Process(target=q_sort, args=(gauche,))
            tri_gauche.start()
            nb_process.value+=1            
        else :
            q_sort(gauche)

        droite = [x for x in Liste[1:] if x >= Liste[0]] # Création du tableau de droite
        q_sort(droite)

        if tri_gauche != -1 :
            tri_gauche.join()
        
        
        tmp = gauche[:] + pivot + droite # Remplissage du tableau trié
        for index, val in enumerate(tmp):
            Liste[index] = val

if __name__ == "__main__":
    N= 60000
    Liste = mp.Array('i', [random.randint(10, 100) for _ in range(N)])
    nb_process=mp.Value('i', 0)
    t1=time.time()
    # print("Avant : ", Liste[:])
    q_sort(Liste)
    # print("Après : ", Liste[:])
    t2=time.time()
    print("Tri rapide avec %d processus d'un tableau de %d éléments : " %(nb_process.value, N))
    print("Temps d'exécution : ", t2-t1)
    print("Vérifions que le tri est correct --> ", end='')
    try :
        assert(all([(Liste[i] <= Liste[i+1]) for i in range(N-1)]))
        print("Le tri est OK !")
    except : print(" Le tri n'a pas marché !")