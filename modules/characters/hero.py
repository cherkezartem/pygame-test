from .character import *
from .bullet import Bullet

class Hero(Character):
    def __init__(self, width, height, name, x, y, speed):
        super().__init__(width, height, name, x, y, speed)
        
        self.jump_speed = BLOCK_SIZE//8
        self.is_crawling = False
        self.is_hold_weapone = False
        self.count_live = 3
        self.heart = Image(BLOCK_SIZE, BLOCK_SIZE, "hero/stats/heart.png", 0, BLOCK_GAP)
        self.empty_heart = Image(BLOCK_SIZE, BLOCK_SIZE, "hero/stats/empty_heart.png", 0, BLOCK_GAP)

        self.anim_move_right = self.create_animation_list("hero/run", 6, False)
        self.anim_move_left = self.create_animation_list("hero/run", 6, True)
        self.anim_breath = self.create_animation_list("hero/breath", 11, False)
        self.anim_crawl_right = self.create_animation_list("hero/crawl", 5, False)
        self.anim_crawl_left = self.create_animation_list("hero/crawl", 5, True)
        self.anim_jump_right = self.create_animation_list("hero/jump", 2, False)
        self.anim_jump_left = self.create_animation_list("hero/jump", 2, True)
        self.anim_weapone_right = self.create_animation_list("hero/shooting_run", 6, False)
        self.anim_weapone_left = self.create_animation_list("hero/shooting_run", 6, True)

    def move(self):
        self.check_collision()
        self.list_key = pygame.key.get_pressed()
        if self.list_key[pygame.K_a] and self.can_move_left:
            self.direction = "l"
            self.move_anim()
            if self.x >= SCREEN_W//2 or map1.MAP_X >= 0:
                self.x -= self.speed
            else:
                map1.MAP_X += self.speed
                for enemy in map1.list_enemy:
                    enemy.x += self.speed
                for bullet in map1.list_bullet:
                    bullet.x += self.speed
        elif self.list_key[pygame.K_d] and self.can_move_right:
            self.direction = "r"
            self.move_anim()
            if self.x <= SCREEN_W//2 or -map1.MAP_X >= (map1.tilemap.width * BLOCK_SIZE) - SCREEN_W: 
                self.x += self.speed
            else: 
                map1.MAP_X -= self.speed
                for enemy in map1.list_enemy:
                    enemy.x -= self.speed
                for bullet in map1.list_bullet:
                    bullet.x -= self.speed
        elif not self.is_crawling and self.jump_counter == 0 and self.can_fall == False:
            self.play_animation(8, self.anim_breath)
        if self.can_fall and self.jump_counter == 0: 
            self.y += self.gravity
            self.change_image(1, self.anim_jump_right, self.anim_jump_left)
        self.jump()
        self.crawl()

    def jump(self):
        if self.list_key[pygame.K_SPACE] and self.can_fall == False:
            self.jump_counter = 23
        if self.jump_counter > 0 and self.can_move_up:
            self.change_image(0, self.anim_jump_right, self.anim_jump_left)
            self.jump_counter -= 1
            self.y -= self.jump_speed

    def crawl(self):
        self.is_crawling = False
        self.speed = self.def_speed
        if self.list_key[pygame.K_s] or not self.can_move_up:
            self.is_crawling = True
            self.speed = self.speed//2

    def move_anim(self):
        if not self.is_crawling:
            if self.is_hold_weapone:
                self.play_animation(4, self.anim_weapone_right, self.anim_weapone_left)
            else:
                self.play_animation(4, self.anim_move_right, self.anim_move_left)
        else:
            self.play_animation(7, self.anim_crawl_right, self.anim_crawl_left)

    def get_rect(self):
        if self.is_crawling:
            return pygame.Rect(self.x + self.width * 0.2, self.y + self.height - BLOCK_SIZE * 1.1, self.width * 0.6, BLOCK_SIZE * 1.1)
        return pygame.Rect(self.x + self.width * 0.2 , self.y + self.height * 0.15, self.width * 0.6, self.height * 0.85)

    def damage(self):
        self.count_live -= 1

    def show_stats(self):
        for count in range(1, 4):
            if count > self.count_live:
                self.empty_heart.x = BLOCK_SIZE * count
                self.empty_heart.show_image()
            else:
                self.heart.x = BLOCK_SIZE * count
                self.heart.show_image()

    def shoot(self):
        if self.is_hold_weapone and not self.is_crawling:
            if self.direction == "r":
                bullet = Bullet(self.x + self.width * 0.5, self.y + self.height * 0.3, "r")
            else:
                bullet = Bullet(self.x + self.width * 0.5 - BLOCK_SIZE, self.y + self.height * 0.3, "l")
            map1.list_bullet.append(bullet)

main_hero = Hero(1.6 * BLOCK_SIZE, 1.6 * BLOCK_SIZE, "hero.png", BLOCK_SIZE, 0, BLOCK_SIZE//10)
# SCREEN_H - 2.6 * BLOCK_SIZE