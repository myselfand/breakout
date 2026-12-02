import pygame
import pymunk
pygame.init()

red = (255,0,0)
white = (255,255,255)
running = True
screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Breakout!")

class Elements(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        pass
    def grid(self):
        pass
class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        pass
    def bounce_gravity(self):
        pass
    def hit(self):
        pass

    def loose(self):
        pass

gun = pygame.Rect(200,700,10,20)
bullet = pygame.Rect(210,710,10,10)
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                gun.x -= 10
            if event.key == pygame.K_RIGHT:
                gun.x += 10
            if event.key == pygame.K_SPACE:
                bullet.y -= 20
    
    screen.fill((0,0,0))
    key = pygame.key.get_pressed()


    for i in range(80,750,40):
      for j in range(40,450,100):
        pygame.draw.rect(screen,(255,0,0),(i,j,40,40),2)
    pygame.draw.rect(screen,white,gun)
    pygame.draw.rect(screen,white,bullet)
    clock.tick(60)
    pygame.display.flip()
pygame.quit()