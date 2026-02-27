import pygame
from pygame.sprite import Sprite
import os
import sys

def resource_path(relative_path):
    """Get absolute path to resource (works for dev and EXE)."""
    try:
        # PyInstaller creates a temp folder and stores files there
        base_path = sys._MEIPASS
    except AttributeError:
        # Normal Python run
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)
class Direction(Sprite):
    def __init__(self, main_game):
        super().__init__()

        self.screen = main_game.screen
        self.settings = main_game.setting
        self.screen_rect = main_game.screen.get_rect()

        # Store original (unscaled) sprites and standing poses
        self.original_sprites_right = self._load_sprites(r'assets/png/char_right/right', 8)
        self.original_sprites_left = self._load_sprites(r'assets/png/char_left/left', 8)
        self.original_sprites_up = self._load_sprites(r'assets/png/char_up/up', 8)
        self.original_sprites_down = self._load_sprites(r'assets/png/char_down/down', 8)

        self.original_stop_right_image = pygame.image.load(r'assets/png/char_gun/gun_rightt.png').convert_alpha()
        self.original_stop_left_image = pygame.image.load(r'assets/png/char_gun/gun_left.png').convert_alpha()
        self.original_stop_down_image = pygame.image.load(r'assets/png/char_gun/gun_down.png').convert_alpha()
        self.original_stop_up_image = pygame.image.load(r'assets/png/char_gun/gun_up.png').convert_alpha()

        # Current animation state variables
        self.current_original_sprites = self.original_sprites_down # Start with down animation frames
        self.current_sprite_index = 0
        self.original_image = self.original_sprites_down[0] # Store the original, unscaled image

        self.rect = self.original_image.get_rect()
        self.rect.center = (self.settings.world_width // 2, self.settings.world_height // 2)

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        # Movement flags
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

        self.animation_speed = 0.2
        self.last_direction = 'down' # To store the last direction for stopping pose and bullet firing

    def _load_sprites(self, base_path, num_frames):
        """Helper to load a series of animation frames."""
        sprites = []
        for i in range(1, num_frames + 1):
            path = f"{base_path}{i}.png"
            sprites.append(pygame.image.load(path).convert_alpha())
        return sprites

    def animate(self):
        pass

    def stop_r(self):
        self.original_image = self.original_stop_right_image
        self.current_sprite_index = 0
        self.moving_right = False
        pass

    def stop_l(self):
        self.moving_left = False
        self.original_image = self.original_stop_left_image
        self.current_sprite_index = 0
        pass

    def stop_d(self):
        self.moving_down = False
        self.original_image = self.original_stop_down_image
        self.current_sprite_index = 0
        pass

    def stop_u(self):
        self.moving_up = False
        self.original_image = self.original_stop_up_image
        self.current_sprite_index = 0
        pass

    def update(self, dt):
        """Update character position and animation."""
        moved = False
        # Determine movement and set current_original_sprites
        if self.moving_right:
            self.x += self.settings.char_speed * dt
            self.current_original_sprites = self.original_sprites_right
            self.last_direction = 'right' # Update last_direction when moving
            moved = True
        if self.moving_left:
            self.x -= self.settings.char_speed * dt
            self.current_original_sprites = self.original_sprites_left
            self.last_direction = 'left' # Update last_direction when moving
            moved = True
        if self.moving_up:
            self.y -= self.settings.char_speed * dt
            self.current_original_sprites = self.original_sprites_up
            self.last_direction = 'up' # Update last_direction when moving
            moved = True
        if self.moving_down:
            self.y += self.settings.char_speed * dt
            self.current_original_sprites = self.original_sprites_down
            self.last_direction = 'down' # Update last_direction when moving
            moved = True

        # Clamp character within world bounds
        self.x = max(0, min(self.x, self.settings.world_width - self.rect.width))
        self.y = max(0, min(self.y, self.settings.world_height - self.rect.height))

        self.rect.x = self.x
        self.rect.y = self.y

        # Handle animation frame progression
        if moved:
            self.current_sprite_index += self.animation_speed * dt * 60
            if self.current_sprite_index >= len(self.current_original_sprites):
                self.current_sprite_index = 0
            self.original_image = self.current_original_sprites[int(self.current_sprite_index)]
        else:
            # If not moving, set to appropriate standing pose based on last direction
            if self.last_direction == 'right':
                self.original_image = self.original_stop_right_image
            elif self.last_direction == 'left':
                self.original_image = self.original_stop_left_image
            elif self.last_direction == 'up':
                self.original_image = self.original_stop_up_image
            elif self.last_direction == 'down':
                self.original_image = self.original_stop_down_image
            # Reset animation index when stopped
            self.current_sprite_index = 0

    def blitme(self, camera):
        """Draw the character at its current location, adjusted by the camera and scaled."""
        # Scale the original image first
        scaled_image = camera.apply_image(self.original_image)
        # Apply the camera's offset to the character's rect (which is still in world coordinates)
        # The camera.apply will also scale the rect's position and size
        self.camera_rect = camera.apply(self.rect)
        self.screen.blit(scaled_image, self.camera_rect)

    def get_last_direction(self): # <--- NEW method
        """Returns the last direction the character was facing."""
        return self.last_direction