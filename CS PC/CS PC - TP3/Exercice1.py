import os, sys

msg = "-- J'ai créé un pipe ! --"

print("Création du pipe :")

(dfr, dfw) = os.pipe()

n = os.write(dfw, msg.encode())

print("Le processus %d a transmis le message %s \n" %(os.getpid(), msg))

msgRecu = os.read(dfr, len(msg))

print("Le processus %d a reçu le message %s \n" %(os.getpid(), msgRecu.decode()))

os.close(dfr)
os.close(dfw)

"chaine chaine"
"chaine chaine"
"chaine chaine"
"chaine chaine"
"chaine chaine"
"chaine chaine"
"chaine chaine"
"chaine chaine"
"chaine chaine"
"chaine chaine"

sys.exit(0)