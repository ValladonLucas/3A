"""
cat fichier | wc : affiche le nombre de lignes, de mots et d'octets d'un fichier
"""

import os, sys
import multiprocessing as mp

if __name__ == "__main__":
    (dfr, dfw) = os.pipe()
    pid = os.fork()

    if pid != 0:

        print("Le processus %d : cat \n" %(os.getpid()))

        os.close(dfr)
        os.dup2(dfw, 1)
        os.close(dfw)

        os.execlp("cat", "cat", "Exercice1.py")

    else:

        print("Le processus %d : wc" %(os.getpid()))

        os.close(dfw)
        os.dup2(dfr, 0)
        os.close(dfr)

        os.execlp("wc", "wc")
    
sys.exit(0)
