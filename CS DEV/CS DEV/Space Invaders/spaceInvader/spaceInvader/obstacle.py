class Obstacle:
    def __init__(self,x,y,canvas):
        self.x = x
        self.y = y
        self.height = 15
        self.width = 100
        self.canvas = canvas
        self.obstacle = self.canvas.create_rectangle(self.x,self.y,self.x+self.width,self.y+self.height,fill="green")
        self.lives = 3

    def destroy(self):
        self.lives -= 1

    def update(self):
        if(self.lives <= 0):
            self.canvas.delete(self.obstacle)

class Obstacles:
    def __init__(self,n,canvas):
        self.all = []
        for i in range(n):
            self.all.append(Obstacle(20+i*200,500,canvas))

    def get_all(self):
        return self.all

    def update(self):
        for obstacle in self.all:
            obstacle.update()
            if(obstacle.lives <= 0):
                self.all.remove(obstacle)
