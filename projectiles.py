import pygame

class Projectile(pygame.sprite.Sprite):
    def __init__(self, image, source, movement, level):
        super().__init__()
        self.image = pygame.image.load(image)
        self.rect = self.image.get_rect(center=source)
        self.movement = movement
        self.level = level

        if self.movement == [0, 0]:
            self.movement[0] = 12
        elif 8 in self.movement or -8 in self.movement:
            self.movement = [x * 1.5 for x in self.movement]

    def update(self):
        if pygame.sprite.spritecollideany(self, self.level.walls):
            self.kill()
        
        self.rect.move_ip(self.movement)

    def draw(self, screen):
        screen.blit(self.image, self.rect)
