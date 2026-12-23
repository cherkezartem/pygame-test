import pygame, os, pytmx
from .settings import screen, BLOCK_SIZE


class Map:
    def __init__(self, name):
        self.path = os.path.abspath(os.path.join(__file__, "..", "..", name))
        self.tilemap = pytmx.load_pygame(self.path)
        self.create_collision()
        self.MAP_X = 0
        self.list_enemy = []
        self.list_bullet = []
    def show_map(self):
        for layer in self.tilemap.visible_layers:
            if layer.name != "collision":
                for x, y, tile in layer:
                    if tile != 0: 
                        image = self.tilemap.get_tile_image_by_gid(tile)
                        image = pygame.transform.scale(image, (BLOCK_SIZE, BLOCK_SIZE))
                        screen.blit(image, (x*BLOCK_SIZE + self.MAP_X, y*BLOCK_SIZE))
    def create_collision(self):
        self.list_collision = []
        layer = self.tilemap.get_layer_by_name("collision")
        multiplier_w = BLOCK_SIZE/self.tilemap.tilewidth
        multiplier_h = BLOCK_SIZE/self.tilemap.tileheight
        for object in layer:
            rect1 = pygame.Rect(object.x * multiplier_w, object.y * multiplier_h, object.width * multiplier_w, object.height * multiplier_h)
            self.list_collision.append(rect1)
map1 = Map("map.tmx")
