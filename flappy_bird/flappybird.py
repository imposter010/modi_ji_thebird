import pygame
import sys
import random

# Initialize pygame
pygame.init()

# ---------------- CONFIGURABLE ASSETS ---------------- #
# You can replace these with your own files
ASSETS = {
    "background": "assets/background.png",     # Background image
    "bird": "assets/bird.png",                 # Bird texture
    "pipe": "assets/pipe.png",                 # Obstacle texture
    "tap_sound": "assets/tap.wav",             # Tap/jump sound
    "fail_sound": "assets/fail.wav",           # Game over sound
    "score_sound": "assets/score.wav",         # Pass obstacle sound
    "bg_music": "assets/background_music.mp3", # Background music
}
# ------------------------------------------------------ #

# Screen settings
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

# Load assets
background = pygame.image.load(ASSETS["background"]).convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

bird_img = pygame.image.load(ASSETS["bird"]).convert_alpha()
bird_img = pygame.transform.scale(bird_img, (50, 35))

pipe_img = pygame.image.load(ASSETS["pipe"]).convert_alpha()
pipe_img = pygame.transform.scale(pipe_img, (70, 400))

tap_sound = pygame.mixer.Sound(ASSETS["tap_sound"])
fail_sound = pygame.mixer.Sound(ASSETS["fail_sound"])
score_sound = pygame.mixer.Sound(ASSETS["score_sound"])

# Background music
pygame.mixer.music.load(ASSETS["bg_music"])
pygame.mixer.music.set_volume(0.5)  # Volume: 0.0 - 1.0
pygame.mixer.music.play(-1)  # Loop indefinitely

# Game variables
gravity = 0.5
bird_movement = 0
game_active = True
score = 0

font = pygame.font.SysFont("Arial", 40)

# Bird setup
bird_rect = bird_img.get_rect(center=(100, HEIGHT // 2))

# Pipe setup
pipe_gap = 180
pipe_speed = 4

def create_pipe():
    random_pipe_pos = random.randint(200, 400)
    bottom_pipe = pipe_img.get_rect(midtop=(WIDTH + 100, random_pipe_pos))
    top_pipe = pipe_img.get_rect(midbottom=(WIDTH + 100, random_pipe_pos - pipe_gap))
    return bottom_pipe, top_pipe

pipe_list = []
SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1200)

# ---------------- GAME LOOP ---------------- #
clock = pygame.time.Clock()

def draw_pipes(pipes):
    for pipe in pipes:
        if pipe.bottom >= HEIGHT:
            screen.blit(pipe_img, pipe)
        else:
            flip_pipe = pygame.transform.flip(pipe_img, False, True)
            screen.blit(flip_pipe, pipe)

def check_collision(pipes):
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            fail_sound.play()
            return False
    if bird_rect.top <= -50 or bird_rect.bottom >= HEIGHT:
        fail_sound.play()
        return False
    return True

def display_score():
    score_surface = font.render(str(int(score)), True, (255, 255, 255))
    score_rect = score_surface.get_rect(center=(WIDTH/2, 50))
    screen.blit(score_surface, score_rect)

def update_pipes(pipes):
    global score
    for pipe in pipes:
        pipe.centerx -= pipe_speed
    pipes = [p for p in pipes if p.right > -50]
    for pipe in pipes:
        if pipe.centerx == bird_rect.centerx:
            score += 0.5
            score_sound.play()
    return pipes

# ---------------- MAIN LOOP ---------------- #
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_active:
                bird_movement = 0
                bird_movement -= 9
                tap_sound.play()
            if event.key == pygame.K_SPACE and not game_active:
                game_active = True
                pipe_list.clear()
                bird_rect.center = (100, HEIGHT // 2)
                bird_movement = 0
                score = 0

        if event.type == SPAWNPIPE:
            pipe_list.extend(create_pipe())

    screen.blit(background, (0, 0))

    if game_active:
        # Bird
        bird_movement += gravity
        bird_rect.centery += bird_movement
        screen.blit(bird_img, bird_rect)
        game_active = check_collision(pipe_list)

        # Pipes
        pipe_list = update_pipes(pipe_list)
        draw_pipes(pipe_list)
        display_score()
    else:
        game_over_surface = font.render("Game Over", True, (255, 50, 50))
        game_over_rect = game_over_surface.get_rect(center=(WIDTH/2, HEIGHT/2))
        screen.blit(game_over_surface, game_over_rect)

    pygame.display.update()
    clock.tick(60)
