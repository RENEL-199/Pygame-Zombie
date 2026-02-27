# ammo.py
import pygame
import os


class Ammo:
    def __init__(self, main_game):
        self.screen = main_game.screen
        self.settings = main_game.setting
        self.sound = main_game.sound # To play out of ammo sound
        self.healthbar = main_game.healthbar # NEW: Get reference to the health bar

        self.current_ammo = self.settings.initial_ammo
        self.max_ammo = self.settings.max_ammo

        # Load the ammo icon image
        self.ammo_image_original = pygame.image.load(r'assets/png/ammo.png').convert_alpha()

        self.icon_width = 30 # Desired width of the ammo icon
        self.icon_height = 30 # Desired height of the ammo icon
        self.ammo_image = pygame.transform.scale(self.ammo_image_original, (self.icon_width, self.icon_height))

        self.padding = 10 # Padding from the edges
        self.text_padding = 5 # Padding between icon and text

        self.font = pygame.font.Font(None, 40) # Font for displaying ammo count

        self.out_of_ammo_played = False

    def draw(self):
        # Calculate health bar's total width and its starting X position
        total_hearts_width = (self.healthbar.hearts_count * self.healthbar.heart_width) + \
                             ((self.healthbar.hearts_count - 1) * self.healthbar.heart_spacing)
        # healthbar_start_x = self.screen.get_width() - total_hearts_width - self.healthbar.padding
        healthbar_height = self.healthbar.heart_height # Assuming all hearts are same height

        # Calculate the Y position for the ammo icon
        # It should be below the health bar, with some padding
        icon_y = healthbar_height + (2 * self.padding) # Below health bar + padding + padding

        # Render the ammo text first to get its width
        ammo_text_surface = self.font.render(f"x {self.current_ammo}", True, (255, 255, 255))
        
        # Calculate the X position for the ammo display (icon + text) to be right-aligned with the screen edge
        # The ammo icon will be on the left of the text for right-alignment
        ammo_display_width = self.icon_width + self.text_padding + ammo_text_surface.get_width()
        
        # Position the icon such that the entire display (icon + text) is right-aligned
        icon_x = self.screen.get_width() - self.padding - ammo_display_width

        # Draw the ammo icon
        self.screen.blit(self.ammo_image, (icon_x, icon_y))

        # Render and draw the ammo count text, to the right of the icon
        ammo_text_x = icon_x + self.icon_width + self.text_padding
        ammo_text_y = icon_y + (self.icon_height // 2) - (ammo_text_surface.get_height() // 2)
        self.screen.blit(ammo_text_surface, (ammo_text_x, ammo_text_y))


    def decrease_ammo(self):
        if self.current_ammo > 0:
            self.current_ammo -= 1
            self.out_of_ammo_played = False # Reset flag when ammo is used
        if self.current_ammo == 0 and not self.out_of_ammo_played:
            # self.sound.out_of_ammo_sfx.play() # Uncomment if you have this sound effect
            self.out_of_ammo_played = True

    def add_ammo(self, amount): # NEW: Method to add ammo
        self.current_ammo += amount
        if self.current_ammo > self.max_ammo:
            self.current_ammo = self.max_ammo
        self.out_of_ammo_played = False # Reset flag if ammo is added

    def reset_ammo(self):
        self.current_ammo = self.settings.initial_ammo
        self.out_of_ammo_played = False # Reset flag on full reload or new game