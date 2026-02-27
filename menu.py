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

class Menu:
    def __init__(self, screen, settings, sound): # Accept sound object
        self.screen = screen
        self.settings = settings
        self.screen_rect = screen.get_rect()
        self.sound = sound # Use the sound object passed in, don't create a new one!

        # Game States
        self.MENU = 0
        self.MECHANICS = 1
        self.PLAYING = 2
        self.QUIT = 3

        # Background images (scaled to full screen)
        # Use .convert() for backgrounds for performance
        self.bg = pygame.image.load(r'assets/png/mainmenu.png').convert()
        self.bg = pygame.transform.scale(self.bg, (self.settings.s_width, self.settings.s_height))

        self.mechanics_bg_image = pygame.image.load(r'assets/png/mechanics.png').convert()
        self.mechanics_bg_image = pygame.transform.scale(self.mechanics_bg_image, (self.settings.s_width, self.settings.s_height))

        # Helper for scaling images (buttons) - use .convert_alpha() for transparency
        def load_and_scale(path, width_ratio):
            image = pygame.image.load(path).convert_alpha()
            orig_w, orig_h = image.get_size()
            new_w = int(self.settings.s_width * width_ratio)
            new_h = int(orig_h * (new_w / orig_w))
            return pygame.transform.scale(image, (new_w, new_h))

        # Load button images and their rects
        self.play_image = load_and_scale(r'assets/png/play.png', 0.3)
        self.play_rect = self.play_image.get_rect(center=(self.screen_rect.centerx, self.screen_rect.centery - 50))

        self.quit_image = load_and_scale(r'assets/png/quit.png', 0.3)
        self.quit_rect = self.quit_image.get_rect(center=(self.play_rect.centerx, self.play_rect.bottom + 80))

        # Adjust position of continue and backmenu buttons relative to screen size
        self.continue_image = load_and_scale(r'assets/png/continue.png', 0.22)
        # Position relative to screen dimensions (e.g., 70% width, 80% height)
        self.continue_rect = self.continue_image.get_rect(center=(self.screen_rect.width * 0.70, self.screen_rect.height * 0.60))

        self.backmenu_image = load_and_scale(r'assets/png/backmenu.png', 0.22)
        self.backmenu_rect = self.backmenu_image.get_rect(center=(self.screen_rect.width * 0.70, self.screen_rect.height * 0.73))

    def handle_event(self, event, current_game_state):
        new_game_state = current_game_state

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if current_game_state == self.MECHANICS:
                    new_game_state = self.MENU
                elif current_game_state == self.MENU:
                    new_game_state = self.QUIT
            if current_game_state == self.MENU:
                if event.key == pygame.K_p:
                    new_game_state = self.MECHANICS
                elif event.key == pygame.K_q:
                    new_game_state = self.QUIT
            elif current_game_state == self.MECHANICS:
                if event.key == pygame.K_c:
                    new_game_state = self.PLAYING
                elif event.key == pygame.K_m:
                    new_game_state = self.MENU

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos
            if current_game_state == self.MENU:
                if self.play_rect.collidepoint(mouse_pos):
                    new_game_state = self.MECHANICS
                    # Now calling play_sfx on the correct, shared Sound object
                    self.sound.play_sfx.play()
                elif self.quit_rect.collidepoint(mouse_pos):
                    new_game_state = self.QUIT
                    # Now calling quit_sfx on the correct, shared Sound object
                    self.sound.quit_sfx.play()
            elif current_game_state == self.MECHANICS:
                if self.continue_rect.collidepoint(mouse_pos):
                    new_game_state = self.PLAYING
                    # Now calling continue_sfx on the correct, shared Sound object
                    self.sound.continue_sfx.play()
                elif self.backmenu_rect.collidepoint(mouse_pos):
                    new_game_state = self.MENU
                    # Now calling backmenu_sfx on the correct, shared Sound object
                    self.sound.backmenu_sfx.play()

        return new_game_state

    def draw(self, current_game_state):
        if current_game_state == self.MENU:
            self.screen.blit(self.bg, (0, 0))
            self.screen.blit(self.play_image, self.play_rect)
            self.screen.blit(self.quit_image, self.quit_rect)
        elif current_game_state == self.MECHANICS:
            self.screen.blit(self.mechanics_bg_image, (0, 0))
            self.screen.blit(self.continue_image, self.continue_rect)
            self.screen.blit(self.backmenu_image, self.backmenu_rect)