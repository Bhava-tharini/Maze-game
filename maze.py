import pygame, sys

pygame.init()

# Maze
maze = [
    ['S','0','1','0'],
    ['1','0','1','0'],
    ['0','0','0','G']
]

ROWS, COLS = len(maze), len(maze[0])
CELL = 100

WIDTH, HEIGHT = COLS*CELL, ROWS*CELL
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Colour Maze ✨")

clock = pygame.time.Clock()

# 🌈 Colours (aesthetic palette)
BG = (245, 240, 255)
WALL = (90, 70, 140)
GRID = (200, 190, 230)
PLAYER = (255, 90, 120)
GOAL = (120, 220, 180)
PATH = (230, 220, 250)

# Find start
for i in range(ROWS):
    for j in range(COLS):
        if maze[i][j] == 'S':
            px, py = i, j

def draw_maze(pulse):
    for i in range(ROWS):
        for j in range(COLS):
            rect = pygame.Rect(j*CELL, i*CELL, CELL, CELL)

            if maze[i][j] == '1':
                pygame.draw.rect(screen, WALL, rect, border_radius=18)
            elif maze[i][j] == 'G':
                pygame.draw.rect(
                    screen,
                    (GOAL[0], GOAL[1], min(255, pulse)),
                    rect,
                    border_radius=25
                )
            else:
                pygame.draw.rect(screen, PATH, rect)

            pygame.draw.rect(screen, GRID, rect, 2, border_radius=18)

def move(dx, dy):
    global px, py
    nx, ny = px + dx, py + dy
    if 0 <= nx < ROWS and 0 <= ny < COLS and maze[nx][ny] != '1':
        px, py = nx, ny

pulse = 150
inc = 3

# 🎮 GAME LOOP
while True:
    clock.tick(12)
    screen.fill(BG)

    pulse += inc
    if pulse > 255 or pulse < 150:
        inc *= -1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                move(-1,0)
            if event.key == pygame.K_DOWN:
                move(1,0)
            if event.key == pygame.K_LEFT:
                move(0,-1)
            if event.key == pygame.K_RIGHT:
                move(0,1)

    draw_maze(pulse)

    # ✨ Glowing Player
    pygame.draw.circle(
        screen,
        (255,180,200),
        (py*CELL + CELL//2, px*CELL + CELL//2),
        CELL//2
    )
    pygame.draw.circle(
        screen,
        PLAYER,
        (py*CELL + CELL//2, px*CELL + CELL//2),
        CELL//3
    )

    # Win
    if maze[px][py] == 'G':
        print("🌸 YOU REACHED THE GOAL 🌸")
        pygame.quit()
        sys.exit()

    pygame.display.update()
