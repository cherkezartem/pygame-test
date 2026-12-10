import pygame, os
from .settings import * 

class Image:
    def __init__(self, width, height, name, x, y):
        self.width = width
        self.height = height
        self.name = name
        self.x = x
        self.y = y
        self.load_image()

    def load_image(self):
        path = os.path.abspath(os.path.join(__file__, "..", "..", "images", self.name))
        image = pygame.image.load(path)
        self.image = pygame.transform.scale(image, (self.width, self.height))
    
    def show_image(self):
        screen.blit(self.image, (self.x, self.y))
        
bg = Image(SCREEN_W, SCREEN_H, "bg.png", 0, 0)