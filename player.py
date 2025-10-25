import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.walk_right = [pygame.image.load(path).convert_alpha() for path in PLAYER_RUN_RIGHT_PATHS]
        self.walk_left = [pygame.image.load(path).convert_alpha() for path in PLAYER_RUN_LEFT_PATHS]
        self.image = self.walk_right[0]
        self.rect = self.image.get_rect(topleft=(PLAYER_START_X, PLAYER_START_Y))

        self.player_anim_count = 0
        self.player_x = PLAYER_START_X
        self.player_y = PLAYER_START_Y
        self.player_speed = PLAYER_SPEED

        self.is_jump = False
        self.jump_count = JUMP_HEIGHT
        self.facing_left = False 

    def handle_input(self):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] and self.player_x > 50:
            self.player_x -= self.player_speed
            self.facing_left = True
        elif keys[pygame.K_RIGHT] and self.player_x < 600:
            self.player_x += self.player_speed
            self.facing_left = False
        
        # Стрибок
        if not self.is_jump and keys[pygame.K_SPACE]:
            self.is_jump = True

    def update_animation(self):
        self.player_anim_count = (self.player_anim_count + 1) % len(self.walk_right)
        
        if self.facing_left:
            self.image = self.walk_left[self.player_anim_count]
        else:
            self.image = self.walk_right[self.player_anim_count]

    def jump(self):
        if self.is_jump:
            if self.jump_count >= -JUMP_HEIGHT:
                neg = 1
                if self.jump_count < 0:
                    neg = -1
                self.player_y -= (self.jump_count ** 2) / 2 * neg
                self.jump_count -= 1
            else:
                self.is_jump = False
                self.jump_count = JUMP_HEIGHT

    def update(self):
        self.handle_input()
        self.jump()
        self.update_animation()
        self.rect.topleft = (self.player_x, self.player_y)

    def reset(self):
        self.player_x = PLAYER_START_X
        self.player_y = PLAYER_START_Y
        self.is_jump = False
        self.jump_count = JUMP_HEIGHT
        self.player_anim_count = 0
        self.image = self.walk_right[0]
        self.facing_left = False