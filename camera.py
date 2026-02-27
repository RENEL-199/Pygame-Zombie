# camera.py

import pygame # Make sure pygame is imported here if it isn't already

class Camera:
    def __init__(self, width, height):
        self.offset_x = 0
        self.offset_y = 0
        self.width = width  # Actual screen width
        self.height = height # Actual screen height
        self.zoom = 1.0 # New: Default zoom level (1.0 means no zoom)

    def set_zoom(self, zoom_factor):
        """Set the zoom level for the camera."""
        # You might want to clamp this to reasonable values (e.g., 0.1 to 5.0)
        self.zoom = max(0.1, min(zoom_factor, 5.0)) # Example clamping

    def get_zoomed_screen_dimensions(self):
        """Calculate the effective screen dimensions after applying zoom."""
        effective_width = self.width / self.zoom
        effective_height = self.height / self.zoom
        return effective_width, effective_height

    def get_world_rect(self): # <--- NEW method
        """Returns a pygame.Rect representing the camera's current visible area in world coordinates."""
        effective_width, effective_height = self.get_zoomed_screen_dimensions()
        return pygame.Rect(self.offset_x, self.offset_y, effective_width, effective_height)

    def update(self, target_rect, screen_rect_actual, world_width=2000, world_height=2000):
        # Calculate effective screen dimensions based on zoom
        effective_width, effective_height = self.get_zoomed_screen_dimensions()

        # Camera offset is calculated based on the effective (zoomed) screen size
        self.offset_x = target_rect.centerx - effective_width // 2
        self.offset_y = target_rect.centery - effective_height // 2

        # Clamp within world bounds, considering the effective screen size
        self.offset_x = max(0, min(self.offset_x, world_width - effective_width))
        self.offset_y = max(0, min(self.offset_y, world_height - effective_height))

    def apply(self, rect):
        # Shift and scale any object's rect based on camera offset and zoom
        # First, apply the standard offset
        shifted_rect = rect.move(-self.offset_x, -self.offset_y)

        # Then, scale the shifted rect by the zoom factor
        # We need to scale both position and size
        scaled_x = shifted_rect.x * self.zoom
        scaled_y = shifted_rect.y * self.zoom
        scaled_width = shifted_rect.width * self.zoom
        scaled_height = shifted_rect.height * self.zoom

        # Return a new rect with the scaled values
        return pygame.Rect(scaled_x, scaled_y, scaled_width, scaled_height)

    def apply_image(self, image):
        # Scale the image itself based on the zoom factor
        # This is crucial for drawing objects larger/smaller when zoomed
        scaled_width = int(image.get_width() * self.zoom)
        scaled_height = int(image.get_height() * self.zoom)
        return pygame.transform.scale(image, (scaled_width, scaled_height))