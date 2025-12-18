import pygame

class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, image):
        super().__init__()
        self.image = pygame.image.load(image)
        self.rect = self.image.get_rect()
        self.rect.topleft = pos

class Door(Tile):
    def __init__(self, pos, unlocked):
        super().__init__(pos, "images/tiles/openDoor31.gif")
        self.unlockedImage = "images/tiles/openDoor31.gif"
        self.lockedImage = "images/tiles/door31.gif"
        self.unlocked = unlocked
    
    def unlock(self):
        self.unlocked = True
        self.image = pygame.image.load(self.unlockedImage)
