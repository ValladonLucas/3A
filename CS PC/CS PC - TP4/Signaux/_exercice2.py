import os, sys, signal

def arret(signal, frame):
    print("\nFin du programme")
    sys.exit(0)

if __name__ == "__main__":

    while True:
        print("Je boucle")
        signal.signal(signal.SIGINT, signal.SIG_IGN)