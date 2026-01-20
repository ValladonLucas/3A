#TODO
#Score

from tkinter import *
from world import World,HEIGHT, WIDTH

def game():
    world.update()
    space_invader.after(20,game)
  
#Création de la fenetre
space_invader = Tk()
space_invader.title("Awesome Space Invader")
space_invader['bg'] = '#7F7F7F'


menu_jeu = Frame(space_invader, height=HEIGHT, width=500)
menu_jeu.pack(side='right')
menu_jeu['bg']='blue'
menu_jeu.pack_propagate(False)


bouton_jeu = Button(menu_jeu, text='Lancer une partie', command= game).pack()
bouton_quitter = Button(menu_jeu, text='Quitter le jeu', command= space_invader.destroy).pack()


canvas = Canvas(space_invader, width=int(WIDTH), height=int(HEIGHT), bg='#7777FF')
canvas.pack()
world = World(canvas)



space_invader.mainloop()

