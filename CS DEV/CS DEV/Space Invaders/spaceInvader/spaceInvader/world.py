from hero import Hero
from alien import Group
from obstacle import Obstacles

HEIGHT = "600"
WIDTH = "1000"

class World:    
    def __init__(self,canvas):
        self.canvas = canvas
        self.level = 1
        self.hero = Hero(self.canvas)
        self.aliens = Group(1,1,self.level,self.canvas)
        self.obstacles = Obstacles(6,self.canvas)
        self.boss_alive = False

        self.canvas.bind_all('<KeyPress-q>',self.hero.start_left)
        self.canvas.bind_all('<KeyPress-d>',self.hero.start_right)
        self.canvas.bind_all('<KeyRelease-q>',self.hero.stop_left)
        self.canvas.bind_all('<KeyRelease-d>',self.hero.stop_right)
        self.canvas.bind_all('<space>',self.hero.fire)

    def update(self):
        self.hero.update()
        self.aliens.update(self.hero)
        self.hero.updateRayons(self.aliens.get_all()+self.obstacles.get_all())
        self.aliens.updateRayons(self.hero.get_all()+self.obstacles.get_all())
        if(self.hero.lives<=0):
            self.game_over()
        self.obstacles.update()
        if(self.aliens.is_dead()):
            if(self.boss_alive):
                self.level += 1
                self.aliens.spawn_wave(self.level)
            else:
                self.aliens.spawn_boss(self.level)
            self.boss_alive = not(self.boss_alive)


    def game_over(self):
        self.hero.stop()
        self.aliens.stop()
