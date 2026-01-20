import os, sys, signal
import time

if __name__ == "__main__":
   
    print("Entrez un nombre entier en moins de 5 secondes")

    pid = os.fork()

    if pid == 0:

        boucle = False

        while not(boucle):
            Nombre = input("Svp un entier : ")
            try:
                Nombre = int(Nombre)
            except ValueError:
                boucle = False
            else:
                boucle = True
        print("Ok merci !!")
        os.kill(os.getppid(), signal.SIGKILL)
        
    else:
        temps = 0
        for i in range(5):
            time.sleep(1)
            temps +=1
        if temps == 5 :
            print("\nTrop tard !!")
            os.kill(pid, signal.SIGKILL)    
