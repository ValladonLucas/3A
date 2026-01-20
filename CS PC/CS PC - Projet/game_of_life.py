import multiprocessing as mp
import random as rand
import sys,time
# Quelques codes d'échappement (tous ne sont pas utilisés)
CLEARSCR="\x1B[2J\x1B[;H"          #  Clear SCreen
CLEAREOS = "\x1B[J"                #  Clear End Of Screen
CLEARELN = "\x1B[2K"               #  Clear Entire LiNe
CLEARCUP = "\x1B[1J"               #  Clear Curseur UP
GOTOYX   = "\x1B[%.2d;%.2dH"       #  ('H' ou 'f') : Goto at (y,x), voir le code

DELAFCURSOR = "\x1B[K"             #  effacer après la position du curseur
CRLF  = "\r\n"                     #  Retour à la ligne

# VT100 : Actions sur le curseur
CURSON   = "\x1B[?25h"             #  Curseur visible
CURSOFF  = "\x1B[?25l"             #  Curseur invisible

# Actions sur les caractères affichables
NORMAL = "\x1B[0m"                  #  Normal
BOLD = "\x1B[1m"                    #  Gras
UNDERLINE = "\x1B[4m"               #  Souligné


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
CL_DARKGRAY="\033[01;30m"               #  Gris foncé
CL_LIGHTRED="\033[01;31m"               #  Rouge clair
CL_LIGHTGREEN="\033[01;32m"             #  Vert clair
CL_YELLOW="\033[01;33m"                 #  Jaune
CL_LIGHTBLU= "\033[01;34m"              #  Bleu clair
CL_LIGHTMAGENTA="\033[01;35m"           #  Magenta clair
CL_LIGHTCYAN="\033[01;36m"              #  Cyan clair
CL_WHITE="\033[01;37m"                  #  Blanc
#-------------------------------------------------------

# Définition de qq fonctions de gestion de l'écran
def effacer_ecran() : print(CLEARSCR,end='')
def erase_line_from_beg_to_curs() : print("\033[1K",end='')
def curseur_invisible() : print(CURSOFF,end='')
def curseur_visible() : print(CURSON,end='')
def move_to(lig, col) : print("\033[" + str(lig) + ";" + str(col) + "f",end='')

def en_couleur(Coul) : print(Coul,end='')


def new_gen(grid) :
    lignes = len(grid)
    colonnes = len(grid[0])

    #On parcourt la grille
    for l in range(lignes):
        for c in range(colonnes):

            #On determine le nombre de voisin en vie
            alive_neighbours = 0
            for i in range(-1,2):
                for j in range(-1,2):
                    if ((l+i>=0 and l+i<lignes) and (c+j>=0 and c+j<colonnes)):
                        alive_neighbours += grid[l + i][c + j]
    
            alive_neighbours -= grid[l][c]

            #Case en sous population
            if grid[l][c] == 1 and alive_neighbours < 2 :
                grid[l][c] = 0
            
            #Case en sur population
            if grid[l][c] == 1 and alive_neighbours > 3 :
                grid[l][c] = 0
            
            #Naissance par reproduction
            if grid[l][c] == 0 and alive_neighbours == 3 :
                grid[l][c] = 1

    #On transmet la grille via le pipe
    s_grid.send(grid)
    sys.exit(0)
    
def display(grid):
    #On efface l'ecran
    effacer_ecran()
    colonnes = len(grid)
    lignes = len(grid[0])

    #On parcourt la grille pour remplacer les zeros et les uns par des caractères plus agreables à l'écran
    for i in range(colonnes) :
        for j in range(lignes):
                if grid[i][j] == 1 :
                    grid[i][j] = '#'
                else :
                    grid[i][j] =' '

    #On affiche la grille
    for i in range(colonnes):
        move_to(i+5,0)
        print(' '.join(grid[i]))
    sys.exit(0)




if __name__ == '__main__':

    lignes= 50
    colonnes = 100

    #On construit une grille aléatoire avec 1/16 d'avoir une cellule dans une case
    prob = [0 for i in range(15)]
    prob[0] = 1
    grid = [[rand.choice(prob) for i in range(colonnes)] for j in range(lignes)]

    #Pipe qui va permettre de transmettre la nouvelle grille
    r_grid,s_grid = mp.Pipe()

    k =0
    while True :
        #On utilisle le multiprocessing afin d'afficher la grille et de calculer la nouvelle
        update_grid = mp.Process(target =new_gen, args =(grid,))
        show_grid = mp.Process(target=display, args=(grid,))

        update_grid.start()
        show_grid.start()
        update_grid.join()
        show_grid.join()
        
        grid = r_grid.recv()

        #On affichache le nombre d'itérations
        k +=1
        print(k)
        time.sleep(0.3)