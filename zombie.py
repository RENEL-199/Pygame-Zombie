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
class Zombie(Sprite):
    def __init__(self, game, x, y):
        super().__init__()
        self.screen = game.screen
        self.speed = game.setting.zombie_speed # Use game.setting.zombie_speed
        self.x = float(x)
        self.y = float(y)

        self.load_images()
        
        self.direction = 'down'
        self.image_index = 0
        self.animation_timer = 0
        
        self.animation_speed_factor = 0.15

        self.original_image = self.animations[self.direction][self.image_index] # Store original image
        self.rect = self.original_image.get_rect() # Rect from original image
        self.rect.topleft = (x, y) # Position in world coordinates

    def load_images(self):
        self.animations = {
            'up': [],
            'down': [],
            'left': [],
            'right': []
        }

        # Base path for assets (adjust if your structure is different)
        # Using a more general path for the base folders
        base_asset_path = r'assets/png/zombie/zombie_'

        # Helper to load animation frames for a given direction
        def _load_frames(direction_name, count):
            frames = []
            for i in range(1, count + 1):
                path = f"{base_asset_path}{direction_name}\\zombie_{direction_name}{i}.png"
                # Load images at their original size, let camera scale them
                frames.append(pygame.image.load(path).convert_alpha())
            return frames

        self.animations['down'] = _load_frames('down', 8)
        self.animations['up'] = _load_frames('up', 8)
        self.animations['left'] = _load_frames('left', 8)
        self.animations['right'] = _load_frames('right', 8)

    def update(self, target_rect, dt): # <--- NEW: dt parameter
        # Calculate direction towards the target (player)
        dx = target_rect.centerx - self.rect.centerx
        dy = target_rect.centery - self.rect.centery
        distance = max(1, (dx**2 + dy**2) ** 0.5) # Avoid division by zero

        # Normalize direction vector
        dx_norm = dx / distance
        dy_norm = dy / distance

        # Update position based on speed and dt
        self.x += dx_norm * self.speed * dt
        self.y += dy_norm * self.speed * dt
        
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # Determine animation direction
        # Prioritize horizontal movement if significant
        if abs(dx_norm) > abs(dy_norm):
            self.direction = 'right' if dx_norm > 0 else 'left'
        else:
            self.direction = 'down' if dy_norm > 0 else 'up'

        # Handle animation frame progression using dt
        # self.animation_speed_factor * dt * 60 approximates frames per second at 60fps
        # Adjust 60 if your target framerate is different or remove it if animation_speed_factor is already frame-rate independent
        self.animation_timer += self.animation_speed_factor * dt * 60
        if self.animation_timer >= len(self.animations[self.direction]):
            self.animation_timer = 0
        
        # Update the original image for drawing, camera will scale it
        self.original_image = self.animations[self.direction][int(self.animation_timer)]


    def draw(self, camera): # <--- NEW: camera parameter
        """Draw the zombie on the screen, adjusted by the camera."""
        # Scale the original image using the camera
        scaled_image = camera.apply_image(self.original_image)
        
        # Apply camera offset and scaling to the zombie's rect
        # The camera.apply method returns a new rect that is both shifted and scaled
        screen_rect = camera.apply(self.rect)
        
        self.screen.blit(scaled_image, screen_rect)