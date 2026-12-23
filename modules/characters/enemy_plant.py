from .character import * 
from .hero import main_hero

class EnemyPlant(Character):
    def __init__(self, width, height, x, y, direction):
        super().__init__(width, height, "plant_enemy/attack/0.png", x, y, 0)
        self.direction = direction
        self.anim_attack_right = self.create_animation_list("plant_enemy/attack", 6, False)
        self.anim_attack_left = self.create_animation_list("plant_enemy/attack", 6, True)
        self.anim_death_right = self.create_animation_list("plant_enemy/death", 6, False)
        self.anim_death_left = self.create_animation_list("plant_enemy/death", 6, True)

        if self.direction == "l":
            self.image = self.anim_attack_left[0]

    def attack(self):
        if self.direction == "r":
            enemy_rect = pygame.Rect(self.x + self.width // 2, self.y + self.height * 0.16, self.width * 0.75, self.height * 0.84) 
        else:
            enemy_rect = pygame.Rect(self.x - self.width // 4, self.y + self.height * 0.16, self.width * 0.75, self.height * 0.84) 

        if main_hero.rect.colliderect(enemy_rect) and self.image_counter == 0:
            self.image_counter = 1
        if self.image_counter == 50 and main_hero.rect.colliderect(enemy_rect):
            main_hero.damage()


    def animation(self):
        if self.alive:
            self.attack()
            if self.image_counter > 0:
                self.play_animation(10, self.anim_attack_right, self.anim_attack_left)
        else:
            self.play_animation(10, self.anim_death_right, self.anim_death_left)
            if self.image_counter >= 59:
                map1.list_enemy.remove(self)

plant_1 = EnemyPlant(1.6 * BLOCK_SIZE, 1.6 * BLOCK_SIZE, BLOCK_SIZE * 4, BLOCK_SIZE * 12.4, "l" )
plant_2 = EnemyPlant(1.6 * BLOCK_SIZE, 1.6 * BLOCK_SIZE, BLOCK_SIZE * 14, BLOCK_SIZE * 8.4, "r" )
map1.list_enemy.append(plant_1)
map1.list_enemy.append(plant_2)