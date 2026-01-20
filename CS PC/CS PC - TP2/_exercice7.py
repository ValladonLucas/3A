import os, sys

N = 3
for i in range(N) :

#__________début des ajouts_________
    if os.fork()>0:
        if os.fork()>0:
            if os.fork()>0:
                os.wait()
# __________fin des ajouts__________

print("Bonjour")
sys.exit(0)