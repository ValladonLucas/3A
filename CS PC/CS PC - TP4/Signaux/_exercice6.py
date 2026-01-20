import os, sys, signal
import time


def AffichageFils(signal, frame):
    print("Je suis le fils")


if __name__ == "__main__":

    N = 6
    pid = os.fork()
    if pid == 0:
        while True:
            signal.signal(signal.SIGUSR1, AffichageFils)            

    else:
        for i in range(N):
            print("Je suis le père")
            time.sleep(1)
            
            if i == 2 or i == 4:
                print("Envoi de SIGUSR1")
                os.kill(pid, signal.SIGUSR1)
        os.kill(0, signal.SIGUSR2)