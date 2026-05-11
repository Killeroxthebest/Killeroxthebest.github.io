import pygame
import random
import os
import math
import sys

print("=" * 60)
print("Christmas Card (Pygame Version) Starting...")
print("=" * 60)

try:
    print("Initializing Pygame...")
    pygame.init()
    print("✓ Pygame initialized")

    # Screen dimensions
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600
    print(f"Creating screen: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Christmas Card - Pygame Version")
    print("✓ Screen created")

    # Colors
    SKY_BLUE = (135, 206, 235)
    GREEN = (34, 139, 34)
    BROWN = (165, 42, 42)
    RED = (220, 20, 60)
    TEAL = (0, 128, 128)
    YELLOW = (255, 255, 0)
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    CORAL = (255, 127, 80)
    LIGHT_BLUE = (173, 216, 230)

    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    print("✓ Colors and clock initialized")

    class Snowflake:
        def __init__(self):
            self.x = random.randint(0, SCREEN_WIDTH)
            self.y = random.randint(0, SCREEN_HEIGHT - 100)
            self.speed_x = random.randint(-2, 2)
            self.speed_y = random.randint(1, 3)
            self.radius = random.randint(2, 5)
            self.landed = False
            
        def update(self):
            if not self.landed:
                self.x += self.speed_x
                self.y += self.speed_y
                
                # Wrap around screen horizontally
                if self.x < 0:
                    self.x = SCREEN_WIDTH
                elif self.x > SCREEN_WIDTH:
                    self.x = 0
                
                # Check if landed on ground
                if self.y >= SCREEN_HEIGHT - 50:
                    self.landed = True
        
        def draw(self, surface):
            if self.landed:
                pygame.draw.circle(surface, RED, (int(self.x), int(self.y)), self.radius)
            else:
                pygame.draw.circle(surface, WHITE, (int(self.x), int(self.y)), self.radius)

    def draw_triangle(surface, color, x, y, size):
        """Draw a triangle (tree shape)"""
        points = [
            (x, y - size),  # top
            (x - size, y + size),  # bottom left
            (x + size, y + size)   # bottom right
        ]
        pygame.draw.polygon(surface, color, points)

    def draw_star(surface, color, x, y, size):
        """Draw a 5-pointed star"""
        points = []
        for i in range(10):
            angle = i * math.pi / 5
            if i % 2 == 0:
                r = size
            else:
                r = size / 2
            px = x + r * math.cos(angle - math.pi / 2)
            py = y + r * math.sin(angle - math.pi / 2)
            points.append((px, py))
        pygame.draw.polygon(surface, color, points)

    print("✓ Classes and functions defined")
    print("=" * 60)
    print("Starting game loop...")
    print("=" * 60)

    def main():
        running = True
        snowflakes = [Snowflake() for _ in range(50)]
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    print("User quit game")
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                        print("ESC pressed, closing game")
            
            # Clear screen with sky blue
            screen.fill(SKY_BLUE)
            
            # Draw ground
            pygame.draw.rect(screen, WHITE, (0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50))
            
            # Draw trees
            draw_triangle(screen, GREEN, 150, 150, 50)
            draw_triangle(screen, GREEN, 280, 200, 60)
            draw_triangle(screen, GREEN, 100, 250, 40)
            
            # Draw tree trunks (brown rectangles)
            pygame.draw.rect(screen, BROWN, (140, 200, 20, 80))
            pygame.draw.rect(screen, BROWN, (270, 260, 20, 90))
            pygame.draw.rect(screen, BROWN, (90, 290, 20, 60))
            
            # Draw presents (colored rectangles under trees)
            pygame.draw.rect(screen, RED, (120, 280, 60, 50))
            pygame.draw.rect(screen, TEAL, (250, 350, 60, 50))
            pygame.draw.rect(screen, YELLOW, (100, 350, 50, 40))
            
            # Draw ornaments (circles on trees)
            pygame.draw.circle(screen, TEAL, (150, 180), 10)
            pygame.draw.circle(screen, CORAL, (200, 150), 10)
            pygame.draw.circle(screen, YELLOW, (150, 220), 10)
            
            # Draw snowman
            pygame.draw.circle(screen, WHITE, (500, 400), 50)  # Bottom
            pygame.draw.circle(screen, WHITE, (500, 300), 40)  # Middle
            pygame.draw.circle(screen, WHITE, (500, 220), 30)  # Top
            
            # Snowman eyes
            pygame.draw.circle(screen, BLACK, (495, 210), 3)
            pygame.draw.circle(screen, BLACK, (505, 210), 3)
            
            # Draw star on top of snowman
            draw_star(screen, YELLOW, 500, 170, 15)
            
            # Draw character (yellow circle with eyes and smile)
            pygame.draw.circle(screen, YELLOW, (650, 350), 40)
            # Eyes
            pygame.draw.circle(screen, BLACK, (640, 340), 5)
            pygame.draw.circle(screen, BLACK, (660, 340), 5)
            # Smile (arc)
            pygame.draw.arc(screen, BLACK, (635, 340, 30, 20), -math.pi, 0, 3)
            
            # Draw text
            text_surface = font.render("I count as a item trust", True, BLACK)
            screen.blit(text_surface, (300, 80))
            
            # Update and draw snowflakes
            for snowflake in snowflakes:
                snowflake.update()
                snowflake.draw(screen)
            
            pygame.display.flip()
            clock.tick(60)

    main()
    print("=" * 60)
    print("Game closed successfully!")
    print("=" * 60)
    pygame.quit()

except Exception as e:
    print("=" * 60)
    print("ERROR OCCURRED:")
    print("=" * 60)
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
    print("=" * 60)
    sys.exit(1)

