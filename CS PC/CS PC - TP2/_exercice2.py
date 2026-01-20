import os, sys

for i in range(3):
    print("(i : %d ) je suis le processus : %d, mon père est: %d, retour : %d" %(i, os.getpid(), os.getppid(), os.fork()))