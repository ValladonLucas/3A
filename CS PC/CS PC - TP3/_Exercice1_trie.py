








(dfr, dfw) = os.pipe()
import os, sys
msg = "-- J'ai créé un pipe ! --"
msgRecu = os.read(dfr, len(msg))
n = os.write(dfw, msg.encode())
os.close(dfr)
os.close(dfw)
print("Création du pipe :")
print("Le processus %d a reçu le message %s \n" %(os.getpid(), msgRecu.decode()))
print("Le processus %d a transmis le message %s \n" %(os.getpid(), msg))
sys.exit(0)
