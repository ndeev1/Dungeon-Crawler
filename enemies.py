import pygame
from levels import *
from projectiles import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, image, pos, health, projectile):
        super().__init__()
        self.image = pygame.image.load(image)
        self.projectile = projectile
        self.rect = self.image.get_rect()
        self.rect.topleft = pos
        self.health = health
        self.projectiles = pygame.sprite.Group

    def fire(self):
        bullet = Projectile(self.projectile, self.rect)
        self.projectiles.add(bullet)
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        self.projectiles.draw(screen)