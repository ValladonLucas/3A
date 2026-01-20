import os, sys, signal, time

def arret(signal, frame):
    print("\nFin du programme")
    sys.exit(0)

if __name__ == "__main__":

    signal.signal(signal.SIGINT, arret)
    
    while True:
        print("Je boucle")
        time.sleep(1)
        
        