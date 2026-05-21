import pygame
from projectiles import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        #image stuff
        self.image = pygame.image.load("images/player.png")
        self.rect = self.image.get_rect()
        self.facing = 8
        #game stuff
        self.movement = [0, 0]
        self.level = None
        self.bullets = pygame.sprite.Group()
        self.aim = [12, 0]
        self.ticks = 0
        #health stuff
        self.health = 75
        self.font = pygame.font.Font(None, 100)
        self.health_text = self.font.render(f"HP: {self.health}", True, ("#FFFFFF"))

    def damage(self, damage):
        #subtract health, render text
        self.health -= damage
        self.health_text = self.font.render(f"HP: {self.health}", True, ("#FFFFFF"))

    def shoot(self):
        #compensate for left/right
        source = None
        if self.facing == 8:
            source = self.rect.topright
        else:
            source = self.rect.topleft
        #create a bullet and add it to the sprite group
        bullet = Projectile("images/fireball.gif", source, self.aim, self.level)
        self.bullets.add(bullet)

    def update(self):
        #move the player, tick
        self.rect.move_ip(self.movement)
        self.ticks += 1

        #check for wall collision
        if len(pygame.sprite.spritecollide(self, self.level.walls, dokill= False)):
            self.movement[0] *= -1
            self.movement[1] *= -1
            #self.facing *= -1
            self.rect.move_ip(self.movement)

        #partially heal player
        if self.health < 80 and self.ticks % 60 == 0:
            self.damage(-1)

        #change the player's aim
        if self.aim != self.movement and self.movement != [0, 0]:
            self.aim = [self.movement[0] * 1.5, self.movement[1] * 1.5]
        self.bullets.update()

        #unlock the door when chest is touched (do later)

    #Controls
    def move_x(self, change):
        #change movement list
        self.movement[0] = change

        #flip the picture if needed
        if self.facing != self.movement[0]:
            self.image = pygame.transform.flip(self.image, 1, 0)
            self.facing *= -1

    def move_y(self, change):
        #change movement list
        self.movement[1] = change
    
    def upLevel(self, level):
        #reset character
        self.movement = [0, 0]
        self.level = level
        self.rect.topleft = level.startPos
        self.facing = 8

    def draw(self, screen):
        #draw player, text, and bullets respectively
        screen.blit(self.image, self.rect)
        screen.blit(self.health_text, (pygame.display.Info().current_h + 50, 10))
        self.bullets.draw(screen)