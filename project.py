import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 500, 500
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
YELLOW = (255, 255, 0)

GRAVITY = 0.5
BOUNCE_DAMPING = 0.5  # 1.0 = endless bouncing, try 0.9 for realistic effect

# Create screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Random Bouncing Ball Animation")

# Ball properties
ball_radius = 20
ball_x = random.randint(ball_radius, WIDTH - ball_radius)
ball_y = random.randint(ball_radius, HEIGHT // 4)
ball_speed_x = random.choice([-5, 5])
ball_speed_y = random.randint(-10, -5)

clock = pygame.time.Clock()
running = True

# Main game loop
while running:
    screen.fill(BLUE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Apply gravity
    ball_speed_y += GRAVITY

    # Update ball position
    ball_x += ball_speed_x
    ball_y += ball_speed_y

    # Collision with bottom
    if ball_y + ball_radius >= HEIGHT:
        ball_y = HEIGHT - ball_radius
        ball_speed_y = -ball_speed_y * BOUNCE_DAMPING

    # Collision with top
    if ball_y - ball_radius <= 0:
        ball_y = ball_radius
        ball_speed_y = -ball_speed_y

    # Collision with left/right walls
    if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
        ball_speed_x = -ball_speed_x

    # Draw ball
    pygame.draw.circle(screen, YELLOW, (int(ball_x), int(ball_y)), ball_radius)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
