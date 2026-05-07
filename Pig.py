#создай игру "Лабиринт"!
from random import randint
from pygame import *
mixer.init()
font.init()
#создай окно игры
window = display.set_mode((700,500))
display.set_caption("Pig Pong")
clock = time.Clock()

#задай фон сцены
background = transform.scale(image.load("sky.jpg"), (700, 500))
game = True
FPS = 60

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, width=65, height=65, psy=0, psx=0):
        super() .__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.speed = player_speed
        self.psy=psy
        self.psx=psx
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

pl1w = False
pl2w = False

class Pig(GameSprite):
    def update(self):
        self.rect.x+=self.psx
        self.rect.y+=self.psy
        if self.rect.y >= 450 or self.rect.y <= 0:
            self.psy*= -1
        
        
            
            

class Plat(GameSprite):
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 495:
            self.rect.y += self.speed

    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 495:
            self.rect.y += self.speed


pl1 = Plat('line.png', -17, 250, 4, width=65, height=85)
pl2 = Plat('line.png', 650, 250, 4, width=65, height=85)

pig = Pig('pig.png', 350,100,0,psy=3,psx=3)

font = font.SysFont('Arial',70)


wait = 30
speed_sc = 0

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if pl1w:
        window.blit(win1,(100,210))
    
    if pl2w:
        window.blit(win2,(100,210))
        

    if pl1w!=True and pl2w!=True:
        window.blit(background,(0,0))

        
        pl1.update_l()
        pl1.reset()

        pl2.update_r()
        pl2.reset()

        pig.reset()
        pig.update()


        if sprite.collide_rect(pl1, pig):
            pig.psx*=-1

        if sprite.collide_rect(pl2, pig):
            pig.psx*=-1

        if wait==0:
            
            speed_sc += 1
            if speed_sc >= 10:
                speed_sc = 0
                if pig.psx < 0:
                    pig.psx-=1
                else:
                    pig.psx+=1
                
                if pig.psy < 0:
                    pig.psy-=1
                else:
                    pig.psy+=1
            wait = 30
            
        else:
            wait-=1

        if pig.rect.x >= 710:
            pl2w = True
            win2 = font.render('Игрок 1 выиграл!',1,(0,255,0))

        
        if pig.rect.x <= -70:
            pl1w = True
            win1 = font.render('Игрок 2 выиграл!',1,(0,255,0))

        
    display.update()
    clock.tick(FPS)
        