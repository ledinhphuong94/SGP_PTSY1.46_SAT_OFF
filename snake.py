import pygame

pygame.init()

# width , height window
WIDTH = 600
HEIGHT= 400
FPS = 10
# CREATE WINDOW 
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake game")
clock = pygame.time.Clock()

# color
BLACK = (0,0,0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
CELL_SIZE = 20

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
        self.body.pop()

    # draw the snake
    def draw(self, screen):
        for segment in self.body:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], CELL_SIZE, CELL_SIZE))

snake = Snake()

# Game loop
running = True
while running:
    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    #  snake move
    snake.move()
    # draw background
    screen.fill(BLACK)

    # draw snake
    snake.draw(screen)

    # update the screen
    pygame.display.update()
    clock.tick(10)

pygame.quit()
