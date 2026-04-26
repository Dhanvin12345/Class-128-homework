import pygame

pygame.init()

white = (255,0,0)

screen_width, screen_height = 500, 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('color changing sprite')

# Mapping of color names to RGB values
colors = {
    'red': pygame.Color('red'),
    'green': pygame.Color('green'),
    'blue': pygame.Color('blue'),
    'yellow': pygame.Color('yellow'),
    'white': pygame.Color('white')
}

current_color = colors['white']

# Circle properties
x, y = 60, 60
radius = 30

clock = pygame.time.Clock()
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_LEFT]: x -= 3
    if pressed[pygame.K_RIGHT]: x += 3
    if pressed[pygame.K_DOWN]: y += 3
    if pressed[pygame.K_UP]: y -= 3

    # Keep circle inside screen
    x = min(max(radius, x), screen_width - radius)
    y = min(max(radius, y), screen_height - radius)

    # Color change logic
    if x == radius:
        current_color = colors['blue']
    elif x == screen_width - radius:
        current_color = colors['yellow']
    elif y == radius:
        current_color = colors['red']
    elif y == screen_height - radius:
        current_color = colors['green']
    else:
        current_color = colors['white']

    screen.fill((0, 0, 0))

    # Draw circle
    pygame.draw.circle(screen, current_color, (x, y), radius)

    pygame.display.flip()
    clock.tick(90)
