import pygame, sys
from levels import *
from player import *
from projectiles import *
from pygame.locals import *
pygame.init()

#Configurations
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
player = Player()
levels = []
current_level = None
level_num = 0
running = True
pygame.mouse.set_visible(False)

clock = pygame.time.Clock()


def restart():
    global player, levels, current_level, level_num
    player = Player()
    levels = [RandomLevel(player)]
    level_num = 0
    current_level = levels[level_num]
    

def main():
    global current_level, running
    restart()
    player.upLevel(current_level)
    while running:
        clock.tick(60)
        
        #player movement
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONUP:
                player.shoot()
        keys = pygame.key.get_pressed()
        player.movement = [0, 0]
        if keys[K_w]:
            player.move_y(-8)
        elif keys[K_a]:
            player.move_x(-8)
        elif keys[K_s]:
            player.move_y(8)
        elif keys[K_d]:
            player.move_x(8)
        elif keys[K_ESCAPE]:
            running = False
            
        if player.rect == current_level.exit.rect:
            restart()
            player.upLevel(current_level)

        screen.fill((0, 0, 0))
        current_level.update()
        current_level.draw(screen)
        pygame.display.flip()
    pygame.quit()
    sys.exit()
main()
