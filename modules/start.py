from .settings import *
from .image import *
from .map import *
from .characters import *

def start_game():
    run = True
    clock = pygame.time.Clock()
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e:
                    main_hero.is_hold_weapone = not main_hero.is_hold_weapone
                if event.key == pygame.K_f:
                    main_hero.shoot()
        bg.show_image()
        main_hero.move()
        map1.show_map()
        main_hero.show_image()
        for enemy in map1.list_enemy:
            enemy.animation()
            enemy.show_image()
        for bullet in map1.list_bullet:
            bullet.move()
            bullet.show_image()
        main_hero.show_stats()
        clock.tick(60)
        pygame.display.flip()
