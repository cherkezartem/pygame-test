import pygame, os
from .settings import * 

class Image:
    def __init__(self, width, height, name, x, y):
        self.width = width
        self.height = height
        self.name = name
        self.x = x
        self.y = y

        self.image = self.load_image(self.name)
        self.image_counter = 0
        self.direction = "r"

    def load_image(self, name, flip = False):
        path = os.path.abspath(os.path.join(__file__, "..", "..", "images", name))
        image = pygame.image.load(path)
        image = pygame.transform.scale(image, (self.width, self.height))
        if flip: 
            image = pygame.transform.flip(image, True, False)
        return image
    def show_image(self):
        screen.blit(self.image, (self.x, self.y))

    def create_animation_list(self, name_dir, count_image, flip):
        list_image = []
        for count in range(count_image):
            image = self.load_image(f"{name_dir}/{count}.png", flip)
            list_image.append(image)
        return list_image

    def play_animation(self, speed_animation, list_right, list_left = False):
        self.image_counter += 1
        if self.image_counter >= speed_animation * len(list_right):
            self.image_counter = 0
        index = self.image_counter//speed_animation
        self.change_image(index, list_right, list_left)

    def change_image(self, index, list_right, list_left = False):
        if list_left and self.direction == "l":
            self.image = list_left[index] 
        else:
            self.image = list_right[index]



bg = Image(SCREEN_W, SCREEN_H, "bg.png", 0, 0)