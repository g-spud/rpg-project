import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up the display
width, height = 800, 600  # You can change these values
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("My First Pygame Window")

# Define colors
WHITE = (255, 255, 255)

# Main loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the screen with white
    screen.fill(WHITE)

    # Update the display
    pygame.display.flip()

# Clean up
pygame.quit()
sys.exit()