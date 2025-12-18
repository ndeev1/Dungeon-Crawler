import pygame
from levels import *
from projectiles import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, image, pos, health, projectile):
        self.image = pygame.image.load(image)
        self.projectile = projectile
        self.rect = self.image.get_rect()
        self.rect.topleft = pos
        self.health = health

    def fire(self):
        bullet = Projectile("images/bullet.gif", self.rect)
