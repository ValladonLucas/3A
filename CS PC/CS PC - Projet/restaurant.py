CLEARSCR="\x1B[2J\x1B[;H"        #  Clear SCReen
CLEAREOS = "\x1B[J"                #  Clear End Of Screen
CLEARELN = "\x1B[2K"               #  Clear Entire LiNe
CLEARCUP = "\x1B[1J"               #  Clear Curseur UP
GOTOYX   = "\x1B[%.2d;%.2dH"       #  Goto at (y,x), voir le code

DELAFCURSOR = "\x1B[K"
CRLF  = "\r\n"                  #  Retour Ã  la ligne

# VT100 : Actions sur le curseur
CURSON   = "\x1B[?25h"             #  Curseur visible
CURSOFF  = "\x1B[?25l"             #  Curseur invisible

# VT100 : Actions sur les caractÃ¨res affichables
NORMAL = "\x1B[0m"                  #  Normal
BOLD = "\x1B[1m"                    #  Gras
UNDERLINE = "\x1B[4m"               #  SoulignÃ©


# VT100 : Couleurs : "22" pour normal intensity
CL_BLACK="\033[22;30m"                  #  Noir. NE PAS UTILISER. On verra rien !!
CL_RED="\033[22;31m"                    #  Rouge
CL_GREEN="\033[22;32m"                  #  Vert
CL_BROWN = "\033[22;33m"                #  Brun
CL_BLUE="\033[22;34m"                   #  Bleu
CL_MAGENTA="\033[22;35m"                #  Magenta
CL_CYAN="\033[22;36m"                   #  Cyan
CL_GRAY="\033[22;37m"                   #  Gris

# "01" pour quoi ? (bold ?)
CL_DARKGRAY="\033[01;30m"               #  Gris foncÃ©
CL_LIGHTRED="\033[01;31m"               #  Rouge clair
CL_LIGHTGREEN="\033[01;32m"             #  Vert clair
CL_YELLOW="\033[01;33m"                 #  Jaune
CL_LIGHTBLU= "\033[01;34m"              #  Bleu clair
CL_LIGHTMAGENTA="\033[01;35m"           #  Magenta clair
CL_LIGHTCYAN="\033[01;36m"              #  Cyan clair
CL_WHITE="\033[01;37m"                  #  Blanc

#-------------------------------------------------------
from multiprocessing import Process, Value, Lock, Semaphore, Queue, Manager, Array
import os, time, math, random, sys
from array import array

def erase_line_from_beg_to_curs() :
    print("\033[1K",end='')

def move_to(lig, col) :
    print("\033[" + str(lig) + ";" + str(col) + "f",end='')

def effacer_ecran() : print(CLEARSCR,end='')

def client(nb_client, nb_commandes_max,tampon):
    while True :
        #On determine le temps entre cette commande et la prochaine
        temps = random.uniform(3, 10)

        if(len(tampon) < nb_commandes_max): 
            #On determine l'id du client ainsi que sa commande
            id_client = random.randint(0,nb_client-1)
            id_commande = ord('A')+random.randint(0,25)

            commande = (id_client,id_commande)

            #On met la commande en attente
            queue.put(commande)
            tampon.append((id_client,chr(id_commande)))
        time.sleep(0.1*temps)

def major_dhomme(nb_serveurs, en_preparation, servies):
    while True :

        #On affiche ce que fait chaque serveur ainsi que la dernière commande servie
        for i in range(nb_serveurs):

            #On récupère dans l'array correspondant la commande que le serveur i prepare
            commande = (en_preparation[2*i], chr(en_preparation[2*i+1]))
            #On affiche quelque chose seulement si la commande n'est pas vide
            if commande != (0, '\x00'):
                move_to(i+1,1)
                erase_line_from_beg_to_curs()
                print(" "*100)
                move_to(i+1,1)
                print("Le serveur",i,"s'occupe de la commande :",commande)

            #On recupere dans l'array correspondant la derniere commande servie par le serveur
            commande = (servies[2*i], chr(servies[2*i+1]))
            #On n'affiche rien si le serveur n'a toujours pas servi de commande
            if commande != (0, '\x00'):
                move_to(i+nb_serveurs+1,1)
                erase_line_from_beg_to_curs()
                print(" "*100)
                move_to(i+nb_serveurs+1,1)
                print("La commande", commande,"a été servie")

        #On affiche la liste d'attente des commandes
        move_to(30,1)
        erase_line_from_beg_to_curs()
        # print(" "*1000)
        move_to(22,1)
        print("Commandes :", tampon)
        time.sleep(0.1)
        

def serveur(i, tampon, en_preparation, servies):
    while True:
        #On recupere une commande en attente puis on la supprime de la liste d'attente
        commande = queue.get()
        tampon.pop(0)

        #On stocke dans l'array correspondant la commande dont le serveur i est responsable
        en_preparation[2*i] = commande[0]
        en_preparation[2*i + 1] = commande[1]

        time.sleep(10)

        #Une fois la commande servie on la stocke dans l'array correspondant
        servies[2*i] = commande[0]
        servies[2*i + 1] = commande[1]

if __name__ == "__main__":
    nb_serveurs = 5
    nb_client = 15
    nb_commandes_max = 8

    serv = [0 for i in range(nb_serveurs)]

    #Liste d'attente qui sert de tampon 
    tampon = Manager().list()
    #Queue des commandes
    queue = Queue()

    #Array partagé par les process qui permettent au major d'homme d'affiché les commandes en préparation et les commandes servies
    en_preparation = Array('i', 2*nb_serveurs)
    servies = Array('i', 2*nb_serveurs)

    effacer_ecran()

    client = Process(target = client, args =(nb_client, nb_commandes_max,tampon))
    major_dhomme = Process(target = major_dhomme, args =(nb_serveurs, en_preparation, servies))
    for i in range(nb_serveurs):
        serv[i] = Process(target = serveur, args = (i,tampon, en_preparation, servies))
        serv[i].start()
    client.start()
    major_dhomme.start()
    for i in range(nb_serveurs):
        serv[i].join()
    major_dhomme.join()
    client.join()

