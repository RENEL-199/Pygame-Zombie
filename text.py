# Text.py

import pygame

class Text:
    def __init__(self, main_game):
        self.screen = main_game.screen
        self.setting = main_game.setting
        self.level = 1

        self.font = pygame.font.Font(None, 80)

    def blitme(self):
        # Re-render the level_text surface every time blitme is called
        self.level_text = self.font.render(f"Level {self.level}", True, (255, 255, 255))
        self.text_rect = self.level_text.get_rect(center=(self.setting.s_width // 2, 50))
        self.screen.blit(self.level_text, self.text_rect)

    def reset_level(self): # <--- ADD THIS METHOD
        """Resets the game level to 1."""
        self.level = 1