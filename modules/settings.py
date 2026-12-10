import pygame


SCREEN_W = 1920
SCREEN_H = 1080
BLOCK_SIZE = SCREEN_H//15
BLOCK_GAP = BLOCK_SIZE//8
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("Pygame")