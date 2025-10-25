import pygame
import random
from settings import *
from player import Player
from ghost import Ghost

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(CAPTION)
        self.icon = pygame.image.load(ICON_PATH).convert_alpha()
        pygame.display.set_icon(self.icon)

        self.clock = pygame.time.Clock()

        self.bg = pygame.image.load(BACKGROUND_PATH).convert_alpha()
        self.bg_x = 0

        self.player = Player()
        self.ghosts = pygame.sprite.Group()
        
        self.total_ghosts_spawned = 0 
        self.ghosts_remaining = MAX_GHOSTS_TO_SPAWN

        self.bg_sound = pygame.mixer.Sound(GAME_MUSIC_PATH)
        self.bg_sound.play(-1) # -1 makes it loop indefinitely

        self.ghost_spawn_event = pygame.USEREVENT + 1
        self._set_next_ghost_timer()

        self.font = pygame.font.Font(FONT_PATH, FONT_SIZE)
        self.lose_label = self.font.render(LOSE_LABEL_TEXT, False, GRAY)
        self.restart_label = self.font.render(RESTART_LABEL_TEXT, False, DARK_GRAY)
        self.restart_label_rect = self.restart_label.get_rect(topleft=(300, 300))
        self.win_label = self.font.render(WIN_LABEL_TEXT, False, WHITE)

        self.gameplay_state = "playing" 
        self.running = True

    def _set_next_ghost_timer(self):
        random_delay = random.randint(GHOST_SPAWN_INTERVAL, GHOST_SPAWN_INTERVAL + 1000)
        pygame.time.set_timer(self.ghost_spawn_event, random_delay)

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if self.gameplay_state == "playing":
                if event.type == self.ghost_spawn_event:
                    if self.total_ghosts_spawned < MAX_GHOSTS_TO_SPAWN:
                        self.ghosts.add(Ghost())
                        self.total_ghosts_spawned += 1
                        self._set_next_ghost_timer()
                    elif not self.ghosts: 
                        self.gameplay_state = "won"
                        pygame.time.set_timer(self.ghost_spawn_event, 0)

            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.gameplay_state != "playing" and self.restart_label_rect.collidepoint(event.pos):
                    self._reset_game()

    def _update_game_state(self):
        if self.gameplay_state == "playing":
            self.player.update()
            self.ghosts.update()

            for ghost in self.ghosts.copy():
                if ghost.rect.x < -ghost.rect.width:
                    self.ghosts.remove(ghost)
                    if self.total_ghosts_spawned <= MAX_GHOSTS_TO_SPAWN: 
                        self.ghosts_remaining -= 1
                    
                    if self.total_ghosts_spawned >= MAX_GHOSTS_TO_SPAWN and not self.ghosts:
                        self.gameplay_state = "won"
                        pygame.time.set_timer(self.ghost_spawn_event, 0) 

            if pygame.sprite.spritecollideany(self.player, self.ghosts):
                self.gameplay_state = "game_over"
                pygame.time.set_timer(self.ghost_spawn_event, 0) 

            self.bg_x -= 2
            if self.bg_x <= -SCREEN_WIDTH:
                self.bg_x = 0
        else:
            mouse = pygame.mouse.get_pos()
            if self.restart_label_rect.collidepoint(mouse):
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
            else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    def _draw_elements(self):
        self.screen.blit(self.bg, (self.bg_x, 0))
        self.screen.blit(self.bg, (self.bg_x + SCREEN_WIDTH, 0))

        if self.gameplay_state == "playing":
            self.screen.blit(self.player.image, self.player.rect)
            self.ghosts.draw(self.screen)

            ghosts_left_display = MAX_GHOSTS_TO_SPAWN - self.total_ghosts_spawned + len(self.ghosts)
            
            display_count = MAX_GHOSTS_TO_SPAWN - (MAX_GHOSTS_TO_SPAWN - self.ghosts_remaining)
            
            ghost_count_text = self.font.render(f"{GHOST_COUNT_LABEL_TEXT}{max(0, self.ghosts_remaining)}", False, BLACK)
            self.screen.blit(ghost_count_text, (SCREEN_WIDTH - ghost_count_text.get_width() - 20, 20))

        elif self.gameplay_state == "game_over":
            self.screen.fill(BACKGROUND_COLOR_GAME_OVER)
            self.screen.blit(self.lose_label, (280, 200))
            self.screen.blit(self.restart_label, self.restart_label_rect)
        
        elif self.gameplay_state == "won":
            self.screen.fill(WIN_SCREEN_COLOR) # Екран перемоги
            self.screen.blit(self.win_label, self.win_label.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 50)))
            self.screen.blit(self.restart_label, self.restart_label_rect)

        pygame.display.update()

    def _reset_game(self):
        self.gameplay_state = "playing"
        self.player.reset()
        self.ghosts.empty()
        self.bg_x = 0
        self.total_ghosts_spawned = 0
        self.ghosts_remaining = MAX_GHOSTS_TO_SPAWN 
        self._set_next_ghost_timer()
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    def run(self):
        while self.running:
            self._handle_events()
            self._update_game_state()
            self._draw_elements()
            self.clock.tick(FPS)
        
        pygame.quit()
