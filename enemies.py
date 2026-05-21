import pygame, random
from levels import *
from projectiles import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, level, image, pos, health, projectile):
        super().__init__()
        self.level = level
        self.image = pygame.image.load(image)
        self.rect = self.image.get_rect()
        self.rect.topleft = pos
        self.health = health
        self.projectile = projectile
        self.projectiles = pygame.sprite.Group()

    def fire(self):
        self.projectiles.add(Projectile(self.projectile, self.rect.center, (-10, 0), self.level))
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        self.projectiles.draw(screen)

    def update(self):
        #fire at random times
        if random.randint(1, 10) == 10:
            self.fire()

        #move randomly
        