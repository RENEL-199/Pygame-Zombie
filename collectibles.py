import pygame
import random
import os

class Collectibles(pygame.sprite.Sprite):
    def __init__(self, game, item_type, x, y):
        super().__init__()
        self.game = game
        self.item_type = item_type

        # Load images for each type
        if self.item_type == 'ammo':
            original_image = pygame.image.load(os.path.join( 'assets', 'png', 'ammo_box.png')).convert_alpha()
            self.image = pygame.transform.scale(original_image, (self.game.setting.collectible_size, self.game.setting.collectible_size))
        elif self.item_type == 'medkit':
            original_image = pygame.image.load(os.path.join( 'assets', 'png', 'medical_kit.png')).convert_alpha()
            self.image = pygame.transform.scale(original_image, (self.game.setting.collectible_size, self.game.setting.collectible_size))
        else:
            self.image = pygame.Surface((self.game.setting.collectible_size, self.game.setting.collectible_size))
            self.image.fill((255, 0, 255)) # Magenta for debugging if type is unknown

        self.rect = self.image.get_rect(center=(x, y))

    def collect(self):
        """Handle collection logic based on item type."""
        if self.item_type == 'ammo':
            self.game.ammo.add_ammo(self.game.setting.ammo_pickup_amount)
            # self.game.sound.ammo_pickup_sfx.play() # Uncomment if you have this sound effect
        elif self.item_type == 'medkit':
            self.game.healthbar.heal(self.game.setting.medkit_heal_amount)
            # self.game.sound.health_pickup_sfx.play() # Uncomment if you have this sound effect
        # Remove the collectible after it's collected
        self.kill()

    def draw(self, camera):
        """Draw the collectible on the screen, adjusted by the camera."""
        self.game.screen.blit(self.image, camera.apply(self.rect))