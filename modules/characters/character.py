from ..image import *
from ..map import map1

class Character(Image):
    def __init__(self, width, height, name, x, y, speed):
        super().__init__(width, height, name, x, y)
        self.speed = speed
        self.def_speed = speed
        self.gravity = BLOCK_SIZE//8
        self.jump_counter = 0 
        self.alive = True

    def get_rect(self):
        return pygame.Rect(self.x + self.width * 0.2 , self.y + self.height * 0.15, self.width * 0.6, self.height * 0.85)


    def check_collision(self):
        self.rect = self.get_rect()
        # pygame.draw.rect(screen, "green", self.hero_rect)
        self.can_move_right = True
        self.can_move_left = True
        self.can_fall = True
        self.can_move_up = True
        for rect in map1.list_collision:
            left_rect = pygame.Rect(map1.MAP_X + rect.x , rect.y + BLOCK_GAP, 1, rect.height - BLOCK_GAP * 2)
            right_rect = pygame.Rect(map1.MAP_X + rect.x + rect.width, rect.y + BLOCK_GAP ,1 , rect.height - BLOCK_GAP * 2)
            top_rect = pygame.Rect(map1.MAP_X + rect.x + BLOCK_GAP, rect.y, rect.width - BLOCK_GAP*2, 1)
            botton_rect = pygame.Rect(map1.MAP_X + rect.x + BLOCK_GAP, rect.y + rect.height, rect.width - BLOCK_GAP*2, 1)
            # pygame.draw.rect(screen, "red", left_rect)
            # pygame.draw.rect(screen, "red", right_rect)
            if self.rect.colliderect(left_rect):
                self.can_move_right = False
            if self.rect.colliderect(right_rect):
                self.can_move_left = False
            if self.rect.colliderect(top_rect):
                self.can_fall = False
                self.y = top_rect.y - self.height + 2
            if self.rect.colliderect(botton_rect):
                self.can_move_up = False
                self.jump_counter = 0