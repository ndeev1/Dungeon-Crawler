import pygame
from projectiles import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("images/player/human.gif")
        self.rect = self.image.get_rect()
        self.movement = [0, 0]
        self.level = None
        self.health = 100
        self.bullets = pygame.sprite.Group()

    def shoot(self):
        bullet = Projectile(self.rect.center, self.movement)
        self.bullets.add(bullet)

    def update(self):
        self.rect.move_ip(self.movement)
        if len(pygame.sprite.spritecollide(self, self.level.walls, dokill= False)):
            self.movement[0] *= -1
            self.movement[1] *= -1
            self.rect.move_ip(self.movement)
        self.bullets.update()
            
    #Controls
    def move_x(self, change):
        self.movement[0] = change
    def move_y(self, change):
        self.movement[1] = change
    
    def upLevel(self, level):
        self.movement = [0, 0]
        self.level = level
        self.rect.topleft = level.startPos

    def downLevel(self, level):
        self.movement = [0, 0]
        self.level = level
        self.rect.topleft = level.endPos

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        self.bullets.draw(screen)
