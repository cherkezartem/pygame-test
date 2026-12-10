from .image import * 
from .map import map1

class Hero(Image):
    def __init__(self, width, height, name, x, y, speed):
        super().__init__(width, height, name, x, y)
        self.speed = speed
        self.gravity = BLOCK_SIZE//8
        self.jump_counter = 0 
        self.jump_speed = BLOCK_SIZE//8

    def move(self):
        self.check_collision()
        self.list_key = pygame.key.get_pressed()
        if self.list_key[pygame.K_a] and self.can_move_left:
            if self.x >= SCREEN_W//2 or map1.MAP_X >= 0:
                self.x -= self.speed
            else:
                map1.MAP_X += self.speed
        elif self.list_key[pygame.K_d] and self.can_move_right:
            if self.x <= SCREEN_W//2 or -map1.MAP_X >= (map1.tilemap.width * BLOCK_SIZE) - SCREEN_W: 
                self.x += self.speed
            else: 
                map1.MAP_X -= self.speed
        if self.can_fall and self.jump_counter == 0: 
            self.y += self.gravity
        self.jump()

    def check_collision(self):
        self.hero_rect = pygame.Rect(self.x + self.width * 0.2 , self.y + self.height * 0.15, self.width * 0.6, self.height * 0.85)
    
        # pygame.draw.rect(screen, "green", self.hero_rect)
        self.can_move_right = True
        self.can_move_left = True
        self.can_fall = True
        self.can_jump = True
        for rect in map1.list_collision:
            left_rect = pygame.Rect(map1.MAP_X + rect.x , rect.y + BLOCK_GAP, 1, rect.height - BLOCK_GAP * 2)
            right_rect = pygame.Rect(map1.MAP_X + rect.x + rect.width, rect.y + BLOCK_GAP ,1 , rect.height - BLOCK_GAP * 2)
            top_rect = pygame.Rect(map1.MAP_X + rect.x + BLOCK_GAP, rect.y, rect.width - BLOCK_GAP*2, 1)
            botton_rect = pygame.Rect(map1.MAP_X + rect.x + BLOCK_GAP, rect.y + rect.height, rect.width - BLOCK_GAP*2, 1)
            # pygame.draw.rect(screen, "red", left_rect)
            # pygame.draw.rect(screen, "red", right_rect)
            if self.hero_rect.colliderect(left_rect):
                self.can_move_right = False
            if self.hero_rect.colliderect(right_rect):
                self.can_move_left = False
            if self.hero_rect.colliderect(top_rect):
                self.can_fall = False
                self.y = top_rect.y - self.height + 2
            if self.hero_rect.colliderect(botton_rect):
                self.can_jump = False
                self.jump_counter = 0

    def jump(self):
        if self.list_key[pygame.K_SPACE] and self.can_fall == False:
            self.jump_counter = 23
        if self.jump_counter > 0 and self.can_jump: 
            self.jump_counter -= 1
            self.y -= self.jump_speed

hero = Hero(1.6 * BLOCK_SIZE, 1.6 * BLOCK_SIZE, "hero.png", BLOCK_SIZE, 0, BLOCK_SIZE//10)
# SCREEN_H - 2.6 * BLOCK_SIZE