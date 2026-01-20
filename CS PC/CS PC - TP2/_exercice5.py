import os, sys, time

N = int(sys.argv[1])

for i in range(N):
    if os.fork() == 0:
        print("Je suis le processus : %d et mon père est : %d" %(os.getpid(), os.getppid()))
        time.sleep(2*i)
        print("On vient d'attendre le processus : %d" %(os.getpid()))
        sys.exit(i)

for i in range(N):
    pid_fils, etat = os.wait()
    print("On vient d'attendre le processus : %d et on est dans l'état : %d" %(pid_fils, os.WEXITSTATUS(etat)))