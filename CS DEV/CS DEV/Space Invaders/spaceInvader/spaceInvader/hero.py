from rayon import Rayons

HEIGHT = "600"
WIDTH = "1000"
class Hero:
    #Notre héro qui va détruire tous les méchants aliens
    def __init__(self,canvas):
        self.width = 150
        self.height = 50
        self.vel = 8
        self.x = int(WIDTH)//2 - self.width//2
        self.y = int(HEIGHT) - self.height - 10
        self.left = False
        self.right = False
        self.canvas = canvas
        self.hero = self.canvas.create_rectangle(self.x,self.y,self.x+self.width,self.y+self.height,fill="yellow")
        self.rayons = Rayons(canvas)
        self.lives = 3
    
    def start_left(self,event):
        self.left = True
        self.right = False

    def stop_left(self,event):
        self.left = False

    def start_right(self,event):
        self.right = True
        self.left = False

    def stop_right(self,event):
        self.right = False

    def update(self):
        if(self.left and self.x - self.vel >= 0):
            self.x -= self.vel
            self.canvas.coords(self.hero,self.x,self.y,self.x+self.width,self.y+self.height)
        elif(self.right and self.x + self.vel + self.width <= int(WIDTH)):
            self.x += self.vel
            self.canvas.coords(self.hero,self.x,self.y,self.x+self.width,self.y+self.height)
    
    def updateRayons(self,ennemies):
        self.rayons.update(ennemies)

    def fire(self,event):
        self.rayons.add(self.x+self.width/2,self.y)

    def get_all(self):
        return [self]

    def destroy(self):
        self.lives -= 1 
        print("Il vous reste :",self.lives,"vie(s)")

    def stop(self):
        self.vel = 0
