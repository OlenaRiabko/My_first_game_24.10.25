import pygame
import random 
from settings import *

class Ghost(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(GHOST_PATH).convert_alpha()
        
        start_x = SCREEN_WIDTH + random.randint(GHOST_SPAWN_X_MIN, GHOST_SPAWN_X_MAX)
        
        self.rect = self.image.get_rect(topleft=(start_x, GHOST_START_Y))
        self.speed = GHOST_SPEED

    def update(self):
        self.rect.x -= self.speed