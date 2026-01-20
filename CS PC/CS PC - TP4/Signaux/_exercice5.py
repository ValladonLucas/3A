import os, sys, signal
import time

def interception(signal, frame):
    print("\nInterception du signal !")
    return None
def arretpere(signal, frame):
    print("\nArrêt du père")
    sys.exit()


if __name__ == "__main__":

    N = 3

    if os.fork() == 0:
        signal.signal(signal.SIGINT, interception)
        while True:
            print("Je suis le fils")
            time.sleep(1)
            

    else:
        signal.signal(signal.SIGINT, arretpere)
        for i in range(N):
            print("Je suis le père")
            time.sleep(1)