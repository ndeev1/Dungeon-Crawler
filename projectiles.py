import pygame

class Projectile(pygame.sprite.Sprite):
    def __init__(self, image, source, movement, level):
        #setup
        super().__init__()
        self.image = pygame.image.load(image)
        self.rect = self.image.get_rect(center = source)
        self.movement = movement
        self.level = level

        #move away from source first
        self.rect.move_ip([self.movement[0] * (4/3), self.movement[1] * (4/3)])

    def hit(self):
        if pygame.sprite.spritecollideany(self, self.level.player):
            self.kill()
    
    def update(self):
        if pygame.sprite.spritecollideany(self, self.level.walls):
            self.kill()
        
        self.rect.move_ip(self.movement)

    def draw(self, screen):
        screen.blit(self.image, self.rect)