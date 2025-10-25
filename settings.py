import pygame

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
CAPTION = "Pygame.my.game"
FPS = 10

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (193, 196, 199)
DARK_GRAY = (115, 132, 148)
BACKGROUND_COLOR_GAME_OVER = (87, 88, 89)
WIN_SCREEN_COLOR = (144, 238, 144) # Світло-зелений для перемоги

# Paths
IMAGES_DIR = "images/"
MUSIC_DIR = "music/"
FONTS_DIR = "fonts/"

ICON_PATH = IMAGES_DIR + "icon_pikachu.png"
BACKGROUND_PATH = IMAGES_DIR + "fone_game.png"
GHOST_PATH = IMAGES_DIR + "ghost.png"

PLAYER_RUN_RIGHT_PATHS = [
    IMAGES_DIR + "Run_right/right1.png",
    IMAGES_DIR + "Run_right/right2.png",
    IMAGES_DIR + "Run_right/right3.png"
]
PLAYER_RUN_LEFT_PATHS = [
    IMAGES_DIR + "Run_left/left1.png",
    IMAGES_DIR + "Run_left/left2.png",
    IMAGES_DIR + "Run_left/left3.png"
]
GAME_MUSIC_PATH = MUSIC_DIR + "game_mp3.mp3"
FONT_PATH = FONTS_DIR + "BitcountInk.ttf"

# Player settings
PLAYER_START_X = 300
PLAYER_START_Y = 400
PLAYER_SPEED = 10
JUMP_HEIGHT = 10

# Enemy settings
GHOST_SPAWN_INTERVAL = 2500  
GHOST_SPEED = 10
GHOST_START_Y = 380 

MAX_GHOSTS_TO_SPAWN = 10 
GHOST_SPAWN_X_MIN = 100   
GHOST_SPAWN_X_MAX = 200  

# Game labels
LOSE_LABEL_TEXT = "GAME OVER"
RESTART_LABEL_TEXT = "RESTART"
WIN_LABEL_TEXT = "YOU WIN!" 
GHOST_COUNT_LABEL_TEXT = "Ghosts: "
FONT_SIZE = 40