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
class Victory:
    def __init__(self, main_game):
        self.screen = main_game.screen
        self.settings = main_game.setting
        self.screen_rect = self.screen.get_rect()
        self.main_game = main_game
        self.sound = Sound()
        # REMOVED: self.sound = Sound()
        # REMOVED: self.sound.victory_sfx.play() # Will be played in blitme with flag

        self.victory_image = pygame.image.load(r'assets/png/victory_screen.png').convert_alpha()
        self.victory_image = pygame.transform.scale(self.victory_image, (self.screen_rect.width, self.screen_rect.height))

        self.mainmenu_image = pygame.image.load(r'assets/png/main_menu.png').convert_alpha()
        self.mainmenu_image = pygame.transform.scale(self.mainmenu_image, (250, 80))
        self.mainmenu_rect = self.mainmenu_image.get_rect(center=(self.screen_rect.centerx, self.screen_rect.bottom - 150))

        self.font = pygame.font.Font(None, 60)
        self.text_color = (0,0,0) # Assuming black for consistency with defeat screen
        self.sound.play_game_bg.stop()  # Stop game background music if playing

    def blitme(self, current_score, high_score):
        """Draw the victory screen, main menu button, score, and high score."""
        # --- NEW: Play sound once when screen is first displayed ---
        if not self.main_game.sound.victory_played:
            self.main_game.sound.victory_sfx.play()
            self.main_game.sound.victory_played = True
        # --- End NEW ---

        self.screen.blit(self.victory_image, (0, 0))
        self.screen.blit(self.mainmenu_image, self.mainmenu_rect)

        # --- EXACT PLACEMENT FOR SCORE AND HIGH SCORE ---
        # Adjusted for separate label and value rendering

        # Position for Score Label

        

        # Position for Score Value
        score_y = self.screen_rect.bottom - 300
        score_value_x = self.screen_rect.left + 1050 # Adjust X for the actual score number
        score_value_text = self.font.render(f"{current_score}", True, self.text_color)
        score_value_rect = score_value_text.get_rect(topleft=(score_value_x, score_y))
        self.screen.blit(score_value_text, score_value_rect)

       
        # Position for High Score Value
        high_score_y = self.screen_rect.bottom - 300
        high_score_value_x = self.screen_rect.left + 500 # Adjust X for the actual high score number
        high_score_value_text = self.font.render(f"{high_score}", True, self.text_color)
        high_score_value_rect = high_score_value_text.get_rect(topleft=(high_score_value_x, high_score_y))
        self.screen.blit(high_score_value_text, high_score_value_rect)
        # --- END EXACT PLACEMENT ---

    def handle_event(self, event):
        """
        Handles events specific to the victory screen,
        like detecting clicks on the 'Main Menu' button.
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if self.mainmenu_rect.collidepoint(mouse_pos):
                self.main_game.game_state = self.main_game.MENU
                self.main_game.healthbar.reset_health()
                self.main_game.level_text.reset_level()
                self.main_game.start_level()
                # --- NEW: Reset sound flags when leaving screen ---
                self.main_game.sound.reset_screen_sounds()
                # --- End NEW ---
                return True
        return False