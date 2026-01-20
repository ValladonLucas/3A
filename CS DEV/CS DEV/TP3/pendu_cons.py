import random
from typing import Type


def choixMot():

    f = open('liste_mots.txt', 'r')
    a = f.readlines()
    f.close()

    liste_mots = []

    for i in a:
        i = i.replace('\n', '')
        i = i.upper()
        liste_mots.append(i)

    return random.choice(liste_mots)

def debutPartie():

    boucle1 = True

    while boucle1 == True:

        debut = input("Voulez-vous commencer une nouvelle partie (O/n) ?\n")
        debut = debut.lower()

        try:
            debut != str(debut)       
        except TypeError:
            print('Veuillez entrer "O" pour "Oui" ou "n" pour "non"\n')
            boucle1 = True
        if debut == 'o':
            boucle1 = False
        if debut == 'n':
            boucle1 = False
            exit()


    mot = choixMot()
    affichage = ""
    affichage += mot[0]

    for i in range(len(mot) - 1):
        affichage += "_"

    tentatives = 8

    alphabet = ['A','Z','E','R','T','Y','U','I','O','P','Q','S','D','F','G','H','J','K','L','M','W','X','C','V','B','N']

    while tentatives > 0:

        print('\nMot à deviner ', len(mot), ' lettres : ', affichage)

        boucle2 = True
        while boucle2 == True :

            lettre = str(input("Proposition de lettre : "))
            lettre = lettre.upper()

            if any(x == lettre for x in alphabet):
                boucle2 = False
            
            else:
                print("Veuillez entrer une lettre de l'alphabet")


        if lettre in mot:
            for i in range(len(mot)):
                if mot[i] == lettre:
                    affichage_int = list(affichage)
                    affichage_int[i] = lettre
                    affichage = "".join(affichage_int)
            boucle2 = True

        if lettre not in mot:
            tentatives -= 1
            print('Raté ! Il vous reste ', tentatives, ' vies\n')
            boucle2 = True
        
        if '_' not in affichage:
            print('\nGagné !!!! Le mot était : ', mot, "\n")
            boucle1 = True
            

        if tentatives == 0:
            print("Perdu\n")
            boucle1 = True


debutPartie()





