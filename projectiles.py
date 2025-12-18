import pygame
from levels import *

class Projectile(pygame.sprite.Sprite):
    def __init__(self, image, source, target):
        self.image = pygame.image.load(image)
        self.source = (source.x, source.y)
        self.rect = self.image.get_rect()
        self.target = (target.x, target.y)

    def update(self):
        momentum = [0, 0]
        if self.target.x > self.source.x:
            momentum[0] = 16
        elif self.target.x < self.source.x:
            momentum[0] = -16
        if self.target.y > self.source.y:
            momentum[0] = 16
        elif self.target.y < self.source.y:
            momentum[0] = -16

        self.rect.move_ip(momentum)

    def draw(self, screen):
        screen.blit(self.image, self.rect)
