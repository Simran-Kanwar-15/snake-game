import pygame
import random
import sys
import os

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 500
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐍 Snake Game Pro Edition")

# Colors
BG_COLOR = (30, 30, 30)
SNAKE_COLOR = (0, 255, 100)
FOOD_COLOR = (255, 80, 80)
GRID_COLOR = (40, 40, 40)
TEXT_COLOR = (255, 255, 255)
GAME_OVER_COLOR = (255, 50, 50)

# Snake settings
snake_speed = 10
clock = pygame.time.Clock()
font = pygame.font.SysFont("Consolas", 25, bold=True)
big_font = pygame.font.SysFont("Consolas", 50, bold=True)

# High score file
HIGH_SCORE_FILE = "highscore.txt"

def load_high_score():
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "r") as f:
            return int(f.read())
    return 0

def save_high_score(score):
    with open(HIGH_SCORE_FILE, "w") as f:
        f.write(str(score))

# Draw grid for better visuals
def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))

# Draw snake
def draw_snake(snake_list):
    for x, y in snake_list:
        pygame.draw.rect(screen, SNAKE_COLOR, [x, y, CELL_SIZE, CELL_SIZE])

# Draw food
def draw_food(food_x, food_y, blink):
    color = FOOD_COLOR if blink else (255, 150, 150)
    pygame.draw.rect(screen, color, [food_x, food_y, CELL_SIZE, CELL_SIZE])

# Draw score and stats
def draw_stats(score, high_score, speed):
    score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
    high_text = font.render(f"High: {high_score}", True, TEXT_COLOR)
    speed_text = font.render(f"Speed: {int(speed)}", True, TEXT_COLOR)
    screen.blit(score_text, [10, 10])
    screen.blit(high_text, [WIDTH // 2 - 50, 10])
    screen.blit(speed_text, [WIDTH - 120, 10])

# Main game loop
def game_loop():
    global snake_speed
    game_over = False
    game_close = False

    x = WIDTH // 2
    y = HEIGHT // 2
    x_change = 0
    y_change = 0

    snake_list = []
    length_of_snake = 1
    snake_speed = 10

    food_x = random.randrange(0, WIDTH - CELL_SIZE, CELL_SIZE)
    food_y = random.randrange(0, HEIGHT - CELL_SIZE, CELL_SIZE)

    score = 0
    high_score = load_high_score()

    blink = True
    blink_timer = 0

    while not game_over:
        while game_close:
            screen.fill(BG_COLOR)
            game_over_text = big_font.render("GAME OVER", True, GAME_OVER_COLOR)
            screen.blit(game_over_text, [WIDTH // 2 - 120, HEIGHT // 2 - 40])
            draw_stats(score, high_score, snake_speed)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -CELL_SIZE
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = CELL_SIZE
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -CELL_SIZE
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = CELL_SIZE
                    x_change = 0

        x += x_change
        y += y_change

        # Border collision
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        screen.fill(BG_COLOR)
        draw_grid()

        # Blink food
        blink_timer += 1
        if blink_timer % 30 == 0:
            blink = not blink
        draw_food(food_x, food_y, blink)

        snake_head = [x, y]
        snake_list.append(snake_head)

        if len(snake_list) > length_of_snake:
            del snake_list[0]

        # Self collision
        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(snake_list)
        draw_stats(score, high_score, snake_speed)
        pygame.display.update()

        # Eating food
        if x == food_x and y == food_y:
            food_x = random.randrange(0, WIDTH - CELL_SIZE, CELL_SIZE)
            food_y = random.randrange(0, HEIGHT - CELL_SIZE, CELL_SIZE)
            length_of_snake += 1
            score += 1
            snake_speed += 0.5

            if score > high_score:
                high_score = score
                save_high_score(high_score)

        clock.tick(snake_speed)

    pygame.quit()
    sys.exit()

# Run game
game_loop()
