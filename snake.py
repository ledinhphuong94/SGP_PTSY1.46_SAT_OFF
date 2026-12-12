import pygame
import random
pygame.init()

# width , height window
WIDTH = 600
HEIGHT= 400
FPS = 10
# color
BLACK = (0,0,0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
CELL_SIZE = 20

# CREATE WINDOW 
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake game")
clock = pygame.time.Clock()

# score
score = 0
font = pygame.font.SysFont(None, 36)

class Snake:
    # constructor
    def __init__(self):
        # list of snake body
        self.body = [
            (100, 100),
            (80, 100),
            (60, 100)
        ]

        # initial direction
        self.direction = (CELL_SIZE, 0)
        self.grow_pending = False
    # movement for the snake
    def move(self):
        # get head position
        headPos = self.body[0]
        head_x, head_y = headPos

        # coor direction
        dx, dy = self.direction

        # new head pos
        new_head = (head_x + dx, head_y + dy)

        # Add new head to the body
        self.body.insert(0, new_head)

        # delete the tail of snake
        if self.grow_pending:
            self.grow_pending = False
        else:
            self.body.pop()

    def grow(self):
        self.grow_pending = True

    # draw the snake
    def draw(self, screen):
        for segment in self.body:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], CELL_SIZE, CELL_SIZE))

    
    # control the snake
    def change_diretion(self, new_direction):
        # ngan chan con ran quay 180 do
        if (self.direction[0] + new_direction[0] == 0 and self.direction[1] + new_direction[1] == 0):
            return
        self.direction = new_direction
class Food:
    def __init__(self):
        self.position = (0, 0)
        self.random_position()
    def random_position(self):
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)
        self.position = (x, y)
    def draw(self, screen):
        pygame.draw.rect(screen, RED, (self.position[0], self.position[1], CELL_SIZE, CELL_SIZE))

snake = Snake()
food = Food()

# Game loop
running = True
game_over = False
while running:
    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                snake.change_diretion((0, -CELL_SIZE))
            elif event.key == pygame.K_DOWN:
                snake.change_diretion((0, CELL_SIZE))
            elif event.key == pygame.K_LEFT:
                snake.change_diretion((-CELL_SIZE, 0))
            elif event.key == pygame.K_RIGHT:
                snake.change_diretion((CELL_SIZE, 0))
    # kiem tra ran va cham voi thuc an
    if game_over:
        continue
    if snake.body[0] == food.position:
        snake.grow()
        food.random_position()
        score += 1

    #  snake move
    snake.move()
    # draw background
    screen.fill(BLACK)

    # draw snake
    snake.draw(screen)
    # draw apple
    food.draw(screen)
    # draw score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # update the screen
    pygame.display.update()
    clock.tick(10)

pygame.quit()
