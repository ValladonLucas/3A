import os, sys, signal
import time

if __name__ == "__main__":

    N = 3

    if os.fork() == 0:
        while True:
            print("Je suis le fils")
            time.sleep(1)

    else:
        for i in range(N):
            print("Je suis le père")
            time.sleep(1)

