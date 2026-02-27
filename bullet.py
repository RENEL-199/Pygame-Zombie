import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    def __init__(self, game, direction):  # `game` is your main game class instance
        super().__init__()

        self.screen = game.screen
        self.settings = game.setting # Get access to settings for bullet properties
        self.color = self.settings.bullet_color
        self.speed = self.settings.bullet_speed

        # Get the character (direction) reference
        character = game.direction

        # Create a rectangle for the bullet using settings dimensions
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width, self.settings.bullet_height)

        # Store the bullet's position as floats for precise movement
        self.x = float(character.rect.centerx)
        self.y = float(character.rect.centery)

        self.direction = direction  # Store which direction the bullet is going

        # Determine initial position and adjust based on character's facing direction
        # This places the bullet slightly offset from the character's center
        # For a character that is 50x70, adjust these offsets as needed
        char_half_width = character.rect.width / 2
        char_half_height = character.rect.height / 2

        if self.direction == 'right':
            self.x = character.rect.right - 5 # Start slightly inside character
            self.rect.centerx = int(self.x)
            self.rect.centery = int(self.y)
        elif self.direction == 'left':
            self.x = character.rect.left + 5 # Start slightly inside character
            self.rect.centerx = int(self.x)
            self.rect.centery = int(self.y)
        elif self.direction == 'up':
            self.y = character.rect.top + 10 # Start slightly inside character
            self.rect.centerx = int(self.x)
            self.rect.centery = int(self.y)
        elif self.direction == 'down':
            self.y = character.rect.bottom - 10 # Start slightly inside character
            self.rect.centerx = int(self.x)
            self.rect.centery = int(self.y)
        else:
            # Fallback (should ideally not happen if direction is always set)
            self.direction = 'right'
            self.x = character.rect.right - 5
            self.rect.centerx = int(self.x)
            self.rect.centery = int(self.y)

    def update(self, dt): # <--- NEW: dt parameter
        """Move the bullet based on its direction."""
        if self.direction == 'up':
            self.y -= self.speed * dt
        elif self.direction == 'down':
            self.y += self.speed * dt
        elif self.direction == 'left':
            self.x -= self.speed * dt
        elif self.direction == 'right':
            self.x += self.speed * dt

        # Update the rect position from float coordinates
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def draw(self, camera): # <--- NEW: camera parameter
        """Draw the bullet on the screen, adjusted by the camera."""
        # Apply camera transformation to the bullet's rect
        screen_rect = camera.apply(self.rect)
        # Draw the bullet as a rectangle (no image for now)
        pygame.draw.rect(self.screen, self.color, screen_rect)