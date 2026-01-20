from pickle import NONE
import sys

if len(sys.argv) == 1:
    print("Aucune moyenne à calculer")
else:
    somme = 0
    for arg in sys.argv[1:]:
        try:
            arg = int(arg)
        except ValueError:
            print("Veuillez entrer un nombre entier entre 0 et 20")
            sys.exit(-1)
        if int(arg) >20 or int(arg) <0:
            print("Note(s) non valide(s)")
            sys.exit(-2)
        somme += int(arg)
    print("Moyenne = %.2f" %(somme/len(sys.argv[1:])))