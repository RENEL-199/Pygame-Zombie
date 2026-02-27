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


class Character(Sprite):
    def __init__(self, main_game):
        super().__init__()
        
     

        self.screen = main_game.screen
        self.settings = main_game.setting
        self.screen_rect = main_game.screen.get_rect()

        self.char = pygame.image.load (r'assets/png/char_gun/gun_rightt.png')
        self.rect = self.char.get_rect()



        self.rect.midbottom = self.screen_rect.midbottom

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)


        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False


    def update(self):
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.char_speed

        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.char_speed

        if self.moving_up and self.rect.top > 0:
            self.y -= self.settings.char_speed

        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.char_speed
        
        self.rect.x = self.x
        self.rect.y = self.y


    def blitme(self):
        self.screen.blit(self.char,self.rect)


       

        
        