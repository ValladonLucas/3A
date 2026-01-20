import os,sys

""" for i in range(4) :
    pid = os.fork()
    if pid != 0 :
        print("Ok !")
        sys.stdout.flush()
    print("Bonjour !")
    sys.stdout.flush()
sys.exit(0) """

N = 10

for e in range(N):
    pid = os.fork()
    if pid == 0:
        print("Je suis le processus %d et je suis le fils de %d" %(os.getpid(), os.getppid()))
        sys.exit(0)
os.wait()
sys.exit(0)