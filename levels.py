import pygame, random
from tiles import *
from player import *
from enemies import *

class Level(pygame.sprite.Sprite):
    def __init__(self, player):
        super().__init__()
        self.player = player
        self.enemies = pygame.sprite.Group()
        self.walls = pygame.sprite.Group()
        self.floors = pygame.sprite.Group()
        self.startPos = [0, 0]
        self.keyPos = [0, 0]
        self.endPos = [0, 0]
        self.entrance = None
        self.key = None
        self.exit = None


    def draw(self, screen):
        #draw the game onto the screen. Bottom layer is first line of code.
        self.walls.draw(screen)
        self.floors.draw(screen)
        self.enemies.draw(screen)
        self.player.draw(screen)
    
    def update(self):
        self.enemies.update()
        self.player.update()

class RandomLevel(Level):
    def __init__(self, player):
        super().__init__(player)
        self.generate_level()

    def placeEntrance(self, game_map):
        #loop from left side until floor is found, then place entrance
        for i in range(len(game_map)):
            for j in range(1, len(game_map[0])):
                if game_map[i][j] == "f":
                    self.startPos = (i * 32, j * 32)
                    game_map[i][j] = "s"
                    return
                
    def placeExit(self, game_map):
        #loop from right side until floor is found, then place exit
        for i in range(len(game_map) - 2, 0, -1):
            for j in range(1, len(game_map[0]) - 1):
                if game_map[i][j] == "f":
                    self.endPos = (i * 32, (j+1) * 32)
                    game_map[i][j] = "e"
                    return
                
    def placeKey(self, game_map):
        #make a key that unlocks the exit: loop from bottom until floor is found, then place key
        for i in range(len(game_map[0]) - 2, 0, -1):
            for j in range(len(game_map)):
                if game_map[j][i] == "f":
                    self.keyPos = (i * 32, j * 32)
                    game_map[j][i] = "k"
                    return

    def draw(self, screen):
        super().draw(screen)
    
    def generate_level(self):
        screen_info = pygame.display.Info()
        game_map = []
        # initialize entire map to walls
        for i in range((screen_info.current_h // 32) + 1):
            game_map.append(["w"] * ((screen_info.current_h // 32) + 1))
        # calculate amount of tiles to convert into floor tiles
        fnum = int((len(game_map) * len(game_map[0])) * 0.5)
        # current number of floor tiles
        count = 0
        # starting tile for dungeon generation
        tile = [len(game_map) // 2, len(game_map[0]) // 2]
        while count < fnum:
            if game_map[tile[0]][tile[1]] != "f":
                game_map[tile[0]][tile[1]] = "f"
                count += 1
            move = random.randint(1, 4)
            if move == 1 and tile[0] > 1:
                tile[0] -= 1
            elif move == 2 and tile[0] < (len(game_map) - 3):
                tile[0] += 1
            elif move == 3 and tile[1] < (len(game_map[0]) - 3):
                tile[1] += 1
            elif move == 4 and tile[1] > 1:
                tile[1] -= 1

        self.placeEntrance(game_map)
        self.placeExit(game_map)
        self.placeKey(game_map)

        #fill in the map with tiles
        for i in range(len(game_map)):  
            for j in range(len(game_map[i])):
                if game_map[i][j] == "w":
                    self.walls.add(Tile((i * 32, j * 32), "images/wall.gif"))
                elif game_map[i][j] == "f":
                    self.floors.add(Tile((i * 32, j * 32), "images/floor.gif"))
                elif game_map[i][j] == "s":
                    self.entrance = Door((i * 32, j * 32), True)
                    self.floors.add(self.entrance)
                elif game_map[i][j] == "k":
                    self.key = Key((i * 32, j * 32))
                    self.floors.add(self.key)
                elif game_map[i][j] == "e":
                    self.exit = Door((i * 32, j * 32), False)
                    self.floors.add(self.exit)
                    enemy = Enemy(self, "images/skeleton.gif", (i * 32, j * 32), 40, "images/bones.gif")
                    self.enemies.add(enemy)