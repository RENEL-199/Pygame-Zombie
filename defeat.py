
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
class Defeat:
    def __init__(self, main_game):
        self.screen = main_game.screen
        self.settings = main_game.setting
        self.screen_rect = self.screen.get_rect()
        self.main_game = main_game
        self.sound = Sound()
        

        

        self.defeat_image = pygame.image.load(r'assets/png/defeat_screen.png').convert_alpha()
        self.defeat_image = pygame.transform.scale(self.defeat_image, (self.screen_rect.width, self.screen_rect.height))

        self.mainmenu_image = pygame.image.load(r'assets/png/backmenu.png').convert_alpha()
        self.mainmenu_image = pygame.transform.scale(self.mainmenu_image, (350, 100))
        self.mainmenu_rect = self.mainmenu_image.get_rect(center=(self.screen_rect.centerx, self.screen_rect.bottom - 150))

        # Font for score display
        self.font = pygame.font.Font(None, 80) # Adjust size as needed
        self.text_color = (0,0,0) # White color for text

    def blitme(self, current_score, high_score):
        """Draw the defeat screen, main menu button, score, and high score."""

        if not self.main_game.sound.gameover_played:
            self.main_game.sound.gameover_sfx.play()
            self.main_game.sound.gameover_played = True
        # --- End NEW ---
        self.screen.blit(self.defeat_image, (0, 0))


        
        score_x = self.screen_rect.left + 1050 # Adjust X to fine-tune horizontal alignment
        score_y = self.screen_rect.bottom - 300 # Adjust Y to fine-tune vertical alignment
        score_text = self.font.render(f"{current_score}", True, self.text_color)
        score_rect = score_text.get_rect(topleft=(score_x, score_y))
        self.screen.blit(score_text, score_rect)

        high_score_x = self.screen_rect.left + 500# Same X as score for alignment
        high_score_y = self.screen_rect.bottom - 300 # Adjust Y (e.g., 80 pixels below previous score_y)
        high_score_text = self.font.render(f"{high_score}", True, self.text_color)
        high_score_rect = high_score_text.get_rect(topleft=(high_score_x, high_score_y))
        self.screen.blit(high_score_text, high_score_rect)
        # --- END EXACT PLACEMENT ---

        # Main Menu Button (position remains the same, at the bottom)
        self.screen.blit(self.mainmenu_image, self.mainmenu_rect)

    def handle_event(self, event):
        """
        Handles events specific to the defeat screen,
        like detecting clicks on the 'Main Menu' button.
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if self.mainmenu_rect.collidepoint(mouse_pos):
                self.main_game.game_state = self.main_game.MENU
                self.main_game.healthbar.reset_health()
                self.main_game.level_text.reset_level()
                self.main_game.start_level()
                return True
        return False