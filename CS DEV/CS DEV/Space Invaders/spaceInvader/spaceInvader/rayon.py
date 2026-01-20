#TODO
#Faire arbre de colision

HEIGHT = "600"
WIDTH = "1000"


class Rayon:
    #Le rayon laser qui tue les méchants aliens
    def __init__(self,x,y,go_up,canvas):
        self.x = x
        self.y = y
        self.canvas = canvas
        self.width = 5
        self.height = 20
        self.vel = 10
        if(go_up):
            self.vel *= -1
        self.rayon = self.canvas.create_rectangle(self.x,self.y,self.x+self.width,self.y+self.height,fill="green")

    def update(self):
        self.y += self.vel
        self.canvas.coords(self.rayon,self.x,self.y,self.x+self.width,self.y+self.height)

    def is_out(self):
        return self.y + self.vel + self.height < 0 or self.y + self.vel > int(HEIGHT)

    def destroyed(self):
        self.canvas.delete(self.rayon)


class Rayons:
    #L'ensemble des rayons qui vont tue les méchants
    def __init__(self,canvas,go_up=True):
        self.all_rayons = []
        self.go_up = go_up
        self.canvas = canvas

    def add(self,x,y):
        self.all_rayons.append(Rayon(x,y,self.go_up,self.canvas))

    def collision(self,ennemies):
        for rayon in self.all_rayons:
            for ennemi in ennemies:
                x_ennemi = ennemi.x
                y_ennemi = ennemi.y
                height_ennemi = ennemi.height
                width_ennemi = ennemi.width
                if(x_ennemi < rayon.x < x_ennemi + width_ennemi and y_ennemi < rayon.y < y_ennemi + height_ennemi):
                    ennemi.destroy()
                    rayon.destroyed()
                    self.all_rayons.remove(rayon)
                elif(x_ennemi < rayon.x + rayon.width < x_ennemi + width_ennemi and y_ennemi < rayon.y < y_ennemi + height_ennemi):
                    ennemi.destroy()
                    rayon.destroyed()
                    self.all_rayons.remove(rayon)
                elif(x_ennemi < rayon.x < x_ennemi + width_ennemi and y_ennemi < rayon.y + rayon.height < y_ennemi + height_ennemi):
                    ennemi.destroy()
                    rayon.destroyed()
                    self.all_rayons.remove(rayon)
                elif(x_ennemi < rayon.x + rayon.width < x_ennemi + width_ennemi and y_ennemi < rayon.y + rayon.height < y_ennemi + height_ennemi):
                    ennemi.destroy()
                    rayon.destroyed()
                    self.all_rayons.remove(rayon)

    def update(self,ennemies):
        self.all_rayons = [x for x in self.all_rayons if not(x.is_out())]
        for rayon in self.all_rayons:
            rayon.update()
        self.collision(ennemies)
