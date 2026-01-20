from rayon import Rayons
from random import random

HEIGHT = "600"
WIDTH = "1000"


class Alien:
    #Différents Aliens
    def __init__(self,x,y,level,canvas):
        self.x = x
        self.y = y
        self.vel = 5 + level
        self.width = 70
        self.height = 50
        self.attack_speed = 0.001*level
        self.alive = True
        self.canvas = canvas
        self.alien = self.canvas.create_rectangle(self.x,self.y,self.x+self.width,self.y+self.height,fill="red")

    def update(self,hero):
        #Actualise la positions de l'alien
        self.x = self.x + self.vel
        if(self.x + self.height >= int(WIDTH) or self.x <= 0):
            self.x -= 2*self.vel
            self.vel *= -1
        self.canvas.coords(self.alien,self.x,self.y,self.x+self.width,self.y+self.height)
        self.is_killing(hero)

    def change(self):
        #Vérifie si l'alien va toucher le bord à la prochaine frame
        if(self.x + self.width + self.vel >= int(WIDTH) or self.x + self.vel <= 0):
            return True
        else:
            return False
    
    def hitBordure(self):
        #Change le sens d'avancement de l'alien et le fais descendre lorsqu'il touche la bordure
        self.x -= 2*self.vel
        self.vel *= -1
        self.y += 10
        self.canvas.coords(self.alien,self.x,self.y,self.x+self.width,self.y+self.height)

    def destroy(self):
        self.canvas.delete(self.alien)
        self.alive = False

    def is_killing(self,hero):
        if(self.y+self.height>=hero.y):
            hero.lives = 0

class Boss(Alien):
    def __init__(self,x,y,level,canvas):
        super().__init__(x,y,level,canvas)
        self.height = 20
        self.width = 200
        self.attack_speed = 0.05*level
        self.vel = 10 + level

class Group:
    #Objets réunissant tous les aliens
    def __init__(self,rows,columns,level,canvas):
        self.group = []
        self.canvas = canvas
        self.rayons = Rayons(canvas,False)
        self.columns = columns
        self.rows = rows
        self.spawn_wave(level)


    def update(self,hero):
        #Actualise le groupe d'alien
        change = False
        for alien in self.group:
            alien.update(hero)
            if(random() < alien.attack_speed):
                self.rayons.add(alien.x,alien.y)
            if(alien.change()):
                change = True
            if(not(alien.alive)):
                self.group.remove(alien)
        if(change):
            for alien in self.group:
                alien.hitBordure()

    def get_all(self):
        return self.group

    def destroy(self,alien):
        for i in range(len(self.group)):
            if(self.group[i] == alien):
                self.group[i].destroyed()
                del self.group[i]
                break

    def updateRayons(self,ennemies):
        self.rayons.update(ennemies)

    def stop(self):
        for alien in self.group:
            alien.vel = 0
            alien.attack_speed = 0
    
    def is_dead(self):
        return len(self.group) == 0

    def spawn_boss(self,level):
        self.group.append(Boss(int(WIDTH)/2,50,level,self.canvas))

    def spawn_wave(self,level):
        for i in range(self.columns):
            for j in range(self.rows):
                self.group.append(Alien(10+100*i,10 + 100*j,level,self.canvas))



