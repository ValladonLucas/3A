import os,sys
N = 10
""" i=1
while os.fork()==0 and i<=N :
    i += 1
print(i)
print(os.getpid())
sys.exit(0) """

for e in range(N):
    pid = os.fork()
    if pid != 0:
        print("Je suis le processus %d et je suis le fils de %d" %(os.getpid(), os.getppid()))
        sys.exit(0)
sys.exit(0)