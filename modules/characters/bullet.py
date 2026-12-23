from ..image import *
from ..map import map1

class Bullet(Image):
    def __init__(self, x, y, direction):
        super().__init__(BLOCK_SIZE, BLOCK_SIZE, "hero/bullet.png", x, y)
        self.direction = direction
        self.speed = BLOCK_SIZE//4
        self.alive = True
        if self.direction == "l":
            self.image = self.load_image(self.name, True)

    def move(self):
        if self.direction == "r":
            self.x += self.speed
        else:
            self.x -= self.speed
        self.check_hit()

    def check_hit(self):
        bullet_rect = pygame.Rect(self.x + self.width * 0.2, self.y + self.height * 0.4, self.width * 0.6, self.height * 0.2)
        for rect in map1.list_collision:
            wall_rect = pygame.Rect(map1.MAP_X + rect.x, rect.y, rect.width, rect.height)
            if bullet_rect.colliderect(wall_rect):
                self.alive = False
        for enemy in map1.list_enemy:
            if enemy.alive and bullet_rect.colliderect(enemy.get_rect()):
                enemy.alive = False
                enemy.image_counter = 0
                self.alive = False
        if self.x > SCREEN_W or self.x < -self.width:
            self.alive = False
        if not self.alive:
            map1.list_bullet.remove(self)
