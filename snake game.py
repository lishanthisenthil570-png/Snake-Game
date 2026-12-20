import pygame
import random
import sys

pygame.init()

WIDTH = 600
HEIGHT = 400
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

def new_game():
    snake = [(300, 200), (280, 200), (260, 200)]
    direction = (CELL, 0)
    food = random_food(snake)
    score = 0
    return snake, direction, food, score

def random_food(snake):
    while True:
        food = (
            random.randrange(0, WIDTH, CELL),
            random.randrange(0, HEIGHT, CELL)
        )
        if food not in snake:
            return food

snake, direction, food, score = new_game()
game_over = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

            if game_over:
                if event.key == pygame.K_r:
                    snake, direction, food, score = new_game()
                    game_over = False
                continue

            if event.key == pygame.K_UP and direction != (0, CELL):
                direction = (0, -CELL)
            elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                direction = (0, CELL)
            elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                direction = (-CELL, 0)
            elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                direction = (CELL, 0)

    if not game_over:
        head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        if (head[0] < 0 or head[0] >= WIDTH or
            head[1] < 0 or head[1] >= HEIGHT or
            head in snake):
            game_over = True
        else:
            snake.insert(0, head)

            if head == food:
                score += 1
                food = random_food(snake)
            else:
                snake.pop()

    screen.fill((0, 0, 0))

    for part in snake:
        pygame.draw.rect(screen, (0, 255, 0),
                         (part[0], part[1], CELL, CELL))

    pygame.draw.rect(screen, (255, 0, 0),
                     (food[0], food[1], CELL, CELL))

    score_text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    if game_over:
        text = font.render("GAME OVER - Press R to Restart", True,
                           (255, 255, 0))
        screen.blit(text, (80, 180))

    pygame.display.update()
    clock.tick(10)