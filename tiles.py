import pygame

class Tile(pygame.sprite.Sprite):
    def __init__(self, pos, image):
        super().__init__()
        #set image and rect
        self.image = pygame.image.load(image)
        self.rect = self.image.get_rect()
        self.rect.topleft = pos

class Door(Tile):
    def __init__(self, pos, unlocked):
        super().__init__(pos, "images/open door.gif")
        self.unlockedImage = "images/open door.gif"
        self.lockedImage = "images/closed door.gif"
        self.unlocked = unlocked
    
    def unlock(self):
        self.unlocked = True
        self.image = pygame.image.load(self.unlockedImage)