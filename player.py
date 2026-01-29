import pygame
from projectiles import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("images/player.png")
        self.rect = self.image.get_rect()
        
        self.movement = [0, 0]
        self.level = None
        self.bullets = pygame.sprite.Group()
        self.aim = [12, 0]
        
        self.health = 100
        self.font = pygame.font.Font(None, 100)
        self.health_text = None

    def shoot(self):
        bullet = Projectile("images/fireball.gif", self.rect.center, self.aim, self.level)
        self.bullets.add(bullet)

    def update(self):
        self.rect.move_ip(self.movement)
        if len(pygame.sprite.spritecollide(self, self.level.walls, dokill= False)):
            self.movement[0] *= -1
            self.movement[1] *= -1
            self.rect.move_ip(self.movement)

        if self.aim != self.movement and self.movement != [0, 0]:
            self.aim = [self.movement[0] * 1.5, self.movement[1] * 1.5]
        self.bullets.update()

        self.health_text = self.font.render(f"HP: {self.health}", True, ("#FFFFFF"))

            
    #Controls
    def move_x(self, change):
        self.movement[0] = change
        
    def move_y(self, change):
        self.movement[1] = change
    
    def upLevel(self, level):
        self.movement = [0, 0]
        self.level = level
        self.rect.topleft = level.startPos

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        screen.blit(self.health_text, (pygame.display.Info().current_h + 20, 10))
        self.bullets.draw(screen)
