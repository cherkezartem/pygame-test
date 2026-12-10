from .settings import *
from .image import *
from .map import *
from .hero import hero

def start_game():
    run = True
    clock = pygame.time.Clock()
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
        bg.show_image()
        map1.show_map()
        hero.move()
        hero.show_image()
        clock.tick(60)
        pygame.display.flip()
