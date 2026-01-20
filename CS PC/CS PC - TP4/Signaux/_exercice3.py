import os, sys, signal
import time

def arret(signal, frame):
    global fin
    print("\nFin du programme")
    fin = True

if __name__ == "__main__":

    fin = False

    signal.signal(signal.SIGINT, arret)
    while fin == False:
        print("Je boucle")
        time.sleep(1)
