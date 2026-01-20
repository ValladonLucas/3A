import time
import random
import multiprocessing as mp
import sys

def travailleur(k_billes, id_p):
    for i in range(m): # On effectue m fois le cycle de tâches
        Demander(k_billes, id_p) # Le processus demande k billes
        print("Il y a %d billes disponibles \n" %nbr_disponible_billes.value) # On affiche le nombre de billes disponibles
        time.sleep(k_billes)
        Rendre(k_billes, id_p) # Le processus rend k billes
        print("Il y a %d billes disponibles \n" %nbr_disponible_billes.value) # On affiche le nombre de billes disponibles
        
def Demander(k_billes, id_p):
    while nbr_disponible_billes.value < k_billes:
        sema.acquire() # Si le nombre de billes dispobiles est inférieur au nombre de billes demandées, on se place dans un sémaphore d'attente
    mutex.acquire() # On protège l'acquisition des billes
    nbr_disponible_billes.value -= k_billes
    print("Le processus %d demande %d billes" %(id_p, k_billes))
    mutex.release()

def Rendre(k_billes, id_p):
    mutex.acquire() # On protège lorsqu'on relâche les billes
    print("Le processus %d rend %d billes" %(id_p, k_billes))
    nbr_disponible_billes.value += k_billes
    mutex.release()
    sema.release() # On relâche le sémaphore d'attente lorsqu'on rend des billes ( il se réactive si le nombre de billes disponible est toujours inféieur au nombre de billes demandées)

def Controleur(max_billes):
    while  True: # On vérifie que le nombre de billes disponible est bien entre 0 et le nombre max de billes et sinon on quitte le programme
        mutex.acquire()
        if 0<=nbr_disponible_billes.value<=max_billes:
            mutex.release()
        else:
            print("Trop de billes sont demandées !")
            sys.exit(0)
        time.sleep(1)
        sys.exit(0)


if __name__ == '__main__':

    N = 10 # Nombre de travailleurs
    m = 5 #Nombre de cycles effectués par le travailleur
    max_billes = 10 #Nombre de billes maximum
    nbr_disponible_billes = mp.Value('i',max_billes) # On initialise la nombre de billes disponibles au nombre maximum de billes
    mutex = mp.Lock()
    sema = mp.Semaphore(1) # Ce dsémaphore va servir à l'attente lorsque le nombre de billes disponibles est insuffisant

    mes_process = [mp.Process(name="Process_[%d]" % i, target= travailleur, args= (random.randint(1, 4), i,)) for i in range(1, N+1)]
    for p in mes_process:
        p.start()

    controleur = mp.Process(target=Controleur,args=(max_billes,))
    controleur.start()

    for p in mes_process:
        p.join()
    controleur.join()
