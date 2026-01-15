import pygame
import random
import sys

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

class Apple:
    def __init__(self):
        self.position = (0, 0)
        self.randomize_position()
    
    def randomize_position(self):
        x = random.randint(0, 31) * 20
        y = random.randint(0, 23) * 20
        self.position = (x, y)
    
    def draw(self):
        pygame.draw.rect(screen, (255, 0, 0), (*self.position, 20, 20))

class Snake:
    def __init__(self):
        self.positions = [(320, 240)]
        self.direction = pygame.K_RIGHT
        self.next_dir = None
        self.length = 1
    
    def move(self):
        x, y = self.positions[0]
        
        if self.direction == pygame.K_UP: y -= 20
        elif self.direction == pygame.K_DOWN: y += 20
        elif self.direction == pygame.K_LEFT: x -= 20
        elif self.direction == pygame.K_RIGHT: x += 20
        
        # Телепортация через границы
        x = x % 640
        y = y % 480
        
        self.positions.insert(0, (x, y))
        if len(self.positions) > self.length:
            self.positions.pop()
    
    def draw(self):
        for pos in self.positions:
            pygame.draw.rect(screen, (0, 255, 0), (*pos, 20, 20))

snake = Snake()
apple = Apple()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key in [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT]:
                snake.direction = event.key
    
    snake.move()
    
    if snake.positions[0] == apple.position:
        snake.length += 1
        apple.randomize_position()
    
    screen.fill((0, 0, 0))
    apple.draw()
    snake.draw()
    pygame.display.update()
    clock.tick(20)