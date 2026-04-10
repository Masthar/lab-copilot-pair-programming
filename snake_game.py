# Import necessary modules
import pygame  # Pygame library for game development
import random  # For random food placement

# Initialize Pygame
pygame.init()

# Define colors (RGB values)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Set up the game window
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake Game")

# Set up the clock for controlling game speed
clock = pygame.time.Clock()
FPS = 60  # Frames per second for screen refresh

# Snake movement speed control
MOVE_DELAY_BASE = 6  # Number of frames between snake moves at start
MIN_MOVE_DELAY = 2   # Fastest allowed movement delay
SPEED_BOOST_INTERVAL = 5  # Score interval to increase speed

# Define block size for snake and food
BLOCK_SIZE = 20

# Font for displaying score
font = pygame.font.SysFont(None, 35)

# Function to draw the snake
def draw_snake(snake_body):
    for block in snake_body:
        pygame.draw.rect(window, GREEN, [block[0], block[1], BLOCK_SIZE, BLOCK_SIZE])

# Function to display score
def display_score(score):
    text = font.render("Score: " + str(score), True, WHITE)
    window.blit(text, [10, 10])

# Main game function
def game_loop():
    # Initial snake position and body
    snake_body = [[WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2]]  # Start in center
    snake_length = 1

    # Initial direction
    direction = 'RIGHT'
    next_direction = direction

    # Initial food position
    food_x = random.randint(0, (WINDOW_WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
    food_y = random.randint(0, (WINDOW_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE

    # Game over flag
    game_over = False

    # Score
    score = 0

    # Movement timer
    move_delay = MOVE_DELAY_BASE
    frame_counter = 0

    # Main game loop
    while not game_over:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and next_direction != 'RIGHT':
                    next_direction = 'LEFT'
                elif event.key == pygame.K_RIGHT and next_direction != 'LEFT':
                    next_direction = 'RIGHT'
                elif event.key == pygame.K_UP and next_direction != 'DOWN':
                    next_direction = 'UP'
                elif event.key == pygame.K_DOWN and next_direction != 'UP':
                    next_direction = 'DOWN'

        # Apply the latest valid direction from input
        direction = next_direction

        # Update movement timer
        frame_counter += 1
        if frame_counter >= move_delay:
            frame_counter = 0

            # Move the snake head based on direction
            head = list(snake_body[0])
            if direction == 'LEFT':
                head[0] -= BLOCK_SIZE
            elif direction == 'RIGHT':
                head[0] += BLOCK_SIZE
            elif direction == 'UP':
                head[1] -= BLOCK_SIZE
            elif direction == 'DOWN':
                head[1] += BLOCK_SIZE

            # Wrap around the walls: appear on the opposite side
            if head[0] < 0:
                head[0] = WINDOW_WIDTH - BLOCK_SIZE
            elif head[0] >= WINDOW_WIDTH:
                head[0] = 0
            if head[1] < 0:
                head[1] = WINDOW_HEIGHT - BLOCK_SIZE
            elif head[1] >= WINDOW_HEIGHT:
                head[1] = 0

            # Check self collision
            for block in snake_body[1:]:
                if block == head:
                    game_over = True

            # Add new head only if still playing
            if not game_over:
                snake_body.insert(0, head)

                # Check if food eaten
                if head[0] == food_x and head[1] == food_y:
                    food_x = random.randint(0, (WINDOW_WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
                    food_y = random.randint(0, (WINDOW_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
                    snake_length += 1
                    score += 1

                    # Speed boost every interval of points
                    move_delay = max(MIN_MOVE_DELAY, MOVE_DELAY_BASE - score // SPEED_BOOST_INTERVAL)
                else:
                    # Remove tail if no food eaten
                    snake_body.pop()

                # Keep snake length
                if len(snake_body) > snake_length:
                    snake_body.pop()

        # Clear the screen
        window.fill(BLACK)

        # Draw food
        pygame.draw.rect(window, RED, [food_x, food_y, BLOCK_SIZE, BLOCK_SIZE])

        # Draw snake
        draw_snake(snake_body)

        # Display score
        display_score(score)

        # Update the display
        pygame.display.update()

        # Control game speed
        clock.tick(FPS)

    # Quit Pygame
    pygame.quit()
    quit()

# Start the game
if __name__ == "__main__":
    game_loop()