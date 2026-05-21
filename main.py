import pygame, sys
from levels import *
from player import *
from projectiles import *
from pygame.locals import *
pygame.init()

#configurations
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
clock = pygame.time.Clock()
running = True
pygame.mouse.set_visible(False)
player = Player()

def restart():
    global player, levels, current_level, level_num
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
        if keys[K_a]:
            player.move_x(-8)
        if keys[K_s]:
            player.move_y(8)
        if keys[K_d]:
            player.move_x(8)
        if keys[K_ESCAPE] or player.health < 1:
            running = False
            
        #level up when you hit an unlocked exit
        if player.rect.colliderect(current_level.exit.rect) and current_level.exit.unlocked:
            restart()
            player.upLevel(current_level)

        #drawing and updating everything
        screen.fill((0, 0, 0))
        current_level.update()
        current_level.draw(screen)
        pygame.display.flip()
    pygame.quit()
    sys.exit()
main()