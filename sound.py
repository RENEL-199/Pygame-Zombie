import pygame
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
class Sound:
    def __init__(self):
        pygame.mixer.init()
        # Ensure your sound files are correctly loaded
        self.gameover_sfx = pygame.mixer.Sound(r'assets/sound/gameover.mp3')
        self.gunshot_sfx = pygame.mixer.Sound(r'assets/sound/gun_shot.wav')
        self.victory_sfx = pygame.mixer.Sound(r'assets/sound/victory.mp3')
        self.roar_sfx = pygame.mixer.Sound(r'assets/sound/roar.mp3')
        self.out_of_ammo_sfx = pygame.mixer.Sound(r'assets/sound/gun_reload.wav')

        # Background music
        self.mainmenu_bg = pygame.mixer.Sound(r'assets/sound/menumusic.mp3')
        self.mechanics_bg = pygame.mixer.Sound(r'assets/sound/mechanicmusic.mp3')
        self.play_game_bg = pygame.mixer.Sound(r'assets/sound/bg2.mp3')

        # Menu button sounds
        self.play_sfx = pygame.mixer.Sound(r'assets/sound/play.mp3')
        self.quit_sfx = pygame.mixer.Sound(r'assets/sound/quit.mp3')
        self.continue_sfx = pygame.mixer.Sound(r'assets/sound/continue.mp3')
        self.backmenu_sfx = pygame.mixer.Sound(r'assets/sound/backmenu.mp3')
        self.hurt_sfx = pygame.mixer.Sound(r'assets/sound/hurt.mp3')


        # Set volume (optional)
        self.gameover_sfx.set_volume(0.7)
        self.gunshot_sfx.set_volume(0.2)
        self.victory_sfx.set_volume(0.7)
        self.roar_sfx.set_volume(0.3) # Adjust volume as needed
        self.mainmenu_bg.set_volume(0.5) # Reduced volume for background music
        self.mechanics_bg.set_volume(0.5)
        self.play_game_bg.set_volume(0.5)
        self.out_of_ammo_sfx.set_volume(0.5)
        self.hurt_sfx.set_volume(0.3)

        # Flags to control one-time sound playback per screen activation
        self.gameover_played = False
        self.victory_played = False
        self.mainmenu_playing = False
        self.mechanics_playing = False
        self.game_playing = False
        self.hurt_playing = False
        


    def stop_all_bg_music(self):
        """Stops all background music tracks."""
        self.mainmenu_bg.stop()
        self.mechanics_bg.stop()
        self.play_game_bg.stop()
        self.hurt_sfx.stop()
        # Reset the playing flags for background music
        self.mainmenu_playing = False
        self.mechanics_playing = False
        self.game_playing = False
        self.hurt_playing= False

    def reset_screen_sounds(self):
        """Resets flags for screen-specific *one-shot* sounds (like gameover/victory).
           Call stop_all_bg_music separately if needed."""
        self.gameover_played = False
        self.victory_played = False