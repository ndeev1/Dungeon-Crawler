import pygame
from levels import *

class Projectile(pygame.sprite.Sprite):
    def __init__(self, source, movement):
        super().__init__()
        self.image = pygame.image.load("images/fireball.gif")
        self.rect = self.image.get_rect(center=source)
        self.movement = movement

    def update(self):
        if self.movement == [0, 0]:
            self.movement[0] = 12
        elif 8 in self.movement or -8 in self.movement:
            self.movement = [x * 1.5 for x in self.movement]
        
        self.rect.move_ip(self.movement)

    def draw(self, screen):
        screen.blit(self.image, self.rect)
