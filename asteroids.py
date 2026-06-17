import pygame
import sys
import math 

pygame.init()
screen=pygame.display.set_mode(size=(750,750))
pygame.display.set_caption('Asteroids')
x=350
y=350

big = pygame.image.load('PyGame/asteroids/ba.png')
mid = pygame.image.load('PyGame/asteroids/ma.png')
small = pygame.image.load('PyGame/asteroids/sa.png')
alien = pygame.image.load('PyGame/asteroids/sship.png')
shine = pygame.image.load('PyGame/asteroids/shinr.png')
bg = pygame.image.load('Pygame/asteroids/bggg.png')

shoot = pygame.mixer.Sound('PyGame/asteroids/shoot.wav')
large = pygame.mixer.Sound('PyGame/asteroids/bangLarge.wav')
small = pygame.mixer.Sound('PyGame/asteroids/bangSmall.wav')

def draw():
    screen.blit(bg, (0,0))

class player(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.ship=pygame.image.load('PyGame/asteroids/batt.png')
        self.image=self.ship
        self.rect=self.image.get_rect()
        self.rect.center=(x,y)
    def update(self):    
        xa,ya=pygame.mouse.get_pos()
        ang=math.degrees(math.atan2(ya,xa))
        self.image=pygame.transform.rotate(self.ship,angle=ang)
        self.rect=self.image.get_rect()

def movement():
    global x
    global y
    pressedkeys=pygame.key.get_pressed()
    if pressedkeys[pygame.K_LEFT] and x>=0:
        x=x-3
    if pressedkeys[pygame.K_RIGHT] and x<=750:
        x=x+3
    if pressedkeys[pygame.K_UP] and y>=0:
        y=y-3
    if pressedkeys[pygame.K_DOWN] and y<=750:
        y=y+3


players=player(x,y)
sprite=pygame.sprite.Group()
sprite.add(players)

while True:
    draw()
    sprite.draw(screen)
    sprite.update()
    players.rect.x=x
    players.rect.y=y
    movement()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
