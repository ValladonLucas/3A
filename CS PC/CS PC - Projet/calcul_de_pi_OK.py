import multiprocessing as mp
import time



def calculer_pi_arc_tan(nbr_iter):
    """ Chaque process va calculer une somme de même taille et ajouter celle-ci dans la variable partagée pi
Arguments:
    n : nombre d'itération du process
"""
    Pi = 0
    for i in range(nbr_iter):
        Pi += 4/(1+ ((i+0.5)/nbr_iter)**2)
    valeur_pi.value += (1/nb_total_iteration)*Pi
    


if __name__ == "__main__" :

    nb_total_iteration = 1000000
    start_time = time.time()

    Nb_process = 1 # max = 8 sur un i7

    nb_iteration_par_process = nb_total_iteration/Nb_process

    listeProcess = [] #On crée la liste qui va contenir tous nos process

    valeur_pi = mp.Value('f',0)


    for i in range(Nb_process) :
        #On crée nos process, on les place dans la listeProcess puis on les lance
        process = mp.Process(target = calculer_pi_arc_tan, args = (int(nb_iteration_par_process),))
        
        listeProcess.append(process)
        process.start()
    
    for p in listeProcess :
        p.join()

    
    print(f"Valeur estimée Pi par la méthode Arc-Tangente avec {Nb_process} processus: ", valeur_pi.value)
    print("Temps d'execution : ", time.time() - start_time)