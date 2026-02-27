import pygame
from sound import Sound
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
class HealthBar:
    def __init__(self, main_game):
        self.screen = main_game.screen
        self.settings = main_game.setting 
        
        self.max_health = 100
        self.current_health = self.max_health
        
        self.padding = 10 
        self.sound = Sound()

        self.heart_full_image = pygame.image.load(r'assets/png/heart.png').convert_alpha()


        self.heart_empty_image = self.heart_full_image.copy()
      
        empty_tint = pygame.Surface(self.heart_empty_image.get_size(), pygame.SRCALPHA)
        empty_tint.fill((100, 100, 100, 150)) 
        self.heart_empty_image.blit(empty_tint, (0,0), special_flags=pygame.BLEND_RGBA_MULT)


        self.hearts_count = 5 
        
        self.health_per_heart = self.max_health / self.hearts_count


        self.heart_width = 30 
        self.heart_height = 30
        self.heart_full_image = pygame.transform.scale(self.heart_full_image, (self.heart_width, self.heart_height))
        self.heart_empty_image = pygame.transform.scale(self.heart_empty_image, (self.heart_width, self.heart_height))
        
   
        self.heart_spacing = 5

    def draw(self):
      
        total_hearts_width = (self.hearts_count * self.heart_width) + ((self.hearts_count - 1) * self.heart_spacing)
        
        start_x = self.screen.get_width() - total_hearts_width - self.padding
        start_y = self.padding


        num_full_hearts = int(self.current_health / self.health_per_heart)
        
        for i in range(self.hearts_count):
            heart_x = start_x + (i * (self.heart_width + self.heart_spacing))
            heart_y = start_y
            
            if i < num_full_hearts:
                
                self.screen.blit(self.heart_full_image, (heart_x, heart_y))
            else:
                
                self.screen.blit(self.heart_empty_image, (heart_x, heart_y))

    def take_damage(self, amount):
        self.current_health -= amount
        self.sound.hurt_sfx.play()
        self.sound.hurt_playing = True
        if self.current_health < 0:
            self.current_health = 0
            

    def heal(self, amount): # NEW: Method to heal
        self.current_health += amount
        if self.current_health > self.max_health:
            self.current_health = self.max_health

    def reset_health(self):
        self.current_health = self.max_health