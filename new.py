import pygame
import sys
import random
import os


from direction import Direction
from settings import Setting
from menu import Menu
from camera import Camera
from zombie import Zombie
from bullet import Bullet
from sound import Sound
from text import Text
from health_bar import HealthBar
from ammo import Ammo
from victory import Victory
from defeat import Defeat 
from collectibles import Collectibles

class Main:
    def __init__(self):
        pygame.init()

        self.clock = pygame.time.Clock()
        self.setting = Setting()

        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

        self.setting.s_width = self.screen.get_width()
        self.setting.s_height = self.screen.get_height()

        pygame.display.set_caption("Final Project")

        self.screen_rect = self.screen.get_rect()

        self.camera = Camera(self.screen_rect.width, self.screen_rect.height)
        self.camera.set_zoom(1.5)

        self.direction = Direction(self)
        self.sound = Sound() 
        self.menu = Menu(self.screen, self.setting, self.sound) 
        self.level_text = Text(self)
        self.healthbar = HealthBar(self)
        self.ammo = Ammo(self)
        self.victory = Victory(self)
        self.defeat = Defeat(self)


        self.MENU = 0
        self.MECHANICS = 1
        self.PLAYING = 2
        self.QUIT = 3
        self.VICTORY_SCREEN = 4
        self.DEFEAT_SCREEN = 5

        self.game_state = self.MENU

        self.game_bg_original = pygame.image.load(r'assets/png/game_bg.png').convert()
        self.game_bg_original = pygame.transform.scale(self.game_bg_original, (self.setting.world_width, self.setting.world_height))
        self.zombies = pygame.sprite.Group()
        self.last_zombie_spawn_time = pygame.time.get_ticks()
        self.bullets = pygame.sprite.Group()
        self.collectibles = pygame.sprite.Group() # Group for collectibles

        self.score = 0
        self.high_score = self._load_high_score()

        self.start_level()

        # REMOVE THESE LINES FROM __init__
        # self.sound.mainmenu_bg.play(-1)
        # self.sound.mainmenu_playing = True


    def _load_high_score(self):
        filepath = os.path.join(sys.path[0], 'high_score.txt')
        try:
            with open(filepath, 'r') as f:
                return int(f.read())
        except (FileNotFoundError, ValueError):
            return 0

    def _save_high_score(self):
        filepath = os.path.join(sys.path[0], 'high_score.txt')
        with open(filepath, 'w') as f:
            f.write(str(self.high_score))

    def run_game(self):
        previous_game_state = None # Initialize to None or a state that ensures music plays initially
        while self.game_state != self.QUIT:
            dt = self.clock.tick(60) / 1000.0
            self.check_events()

            # Handle music transitions only when the state changes
            if self.game_state != previous_game_state:
                self.sound.stop_all_bg_music() # Stop any currently playing background music
                self.sound.reset_screen_sounds() # Reset one-shot sound flags

                if self.game_state == self.MENU:
                    self.sound.mainmenu_bg.play(-1)
                    self.sound.mainmenu_playing = True
                elif self.game_state == self.MECHANICS:
                    self.sound.mechanics_bg.play(-1)
                    self.sound.mechanics_playing = True
                elif self.game_state == self.PLAYING:
                    self.sound.play_game_bg.play(-1)
                    self.sound.game_playing = True
                elif self.game_state == self.VICTORY_SCREEN and not self.sound.victory_played:
                    self.sound.victory_sfx.play()
                    self.sound.victory_played = True
                elif self.game_state == self.DEFEAT_SCREEN and not self.sound.gameover_played:
                    self.sound.gameover_sfx.play()
                    self.sound.gameover_played = True

            previous_game_state = self.game_state # Update previous state for next frame

            if self.game_state == self.PLAYING:
                self.direction.update(dt)
                self.camera.update(self.direction.rect, self.screen_rect,
                                   self.setting.world_width, self.setting.world_height)

                self._update_zombies(dt)
                self._update_bullets(dt)
                self._check_bullet_zombie_collisions()
                self._check_player_collectible_collisions()
                self.zombie_player_collision()
                self.level_up()

            self.update_screen()

        self._save_high_score()
        pygame.quit()
        sys.exit()

    def level_up(self):
        if len(self.zombies) == 0:
            if self.level_text.level < 5:
                self.level_text.level += 1
                self.setting.zombie_speed += 0.2
                self.start_level()
            else:
                if self.score > self.high_score:
                    self.high_score = self.score
                self.game_state = self.VICTORY_SCREEN

    def zombie_player_collision(self):
        for zombie in self.zombies:
            if zombie.rect.colliderect(self.direction.rect):
                
                self.healthbar.take_damage(amount=0.5)
                if self.healthbar.current_health <= 0:
                    pygame.time.delay(500)
                    if self.score > self.high_score:
                        self.high_score = self.score
                    self.game_state = self.DEFEAT_SCREEN

    def start_level(self):
        # When starting a new level from PLAYING, ensure background music continues.
        # When starting from MENU (e.g., initial game start), this resets score/ammo.
        if self.game_state == self.MENU: # Only reset if coming from menu (new game)
            self.score = 0
            self.healthbar.reset_health()
            self.ammo.reset_ammo()
            self.level_text.level = 1

        self.zombies.empty()
        self.bullets.empty()
        self.collectibles.empty()

        num_zombies = max(1, self.level_text.level * 5)
        for i in range(num_zombies):
            while True:
                side = random.choice(["top", "bottom", "left", "right"])

                cam_world_x, cam_world_y, cam_world_width, cam_world_height = self.camera.get_world_rect()
                buffer = 300

                if side == "top":
                    x = random.uniform(cam_world_x - buffer, cam_world_x + cam_world_width + buffer)
                    y = random.uniform(cam_world_y - buffer, cam_world_y - 50)
                elif side == "bottom":
                    x = random.uniform(cam_world_x - buffer, cam_world_x + cam_world_width + buffer)
                    y = random.uniform(cam_world_y + cam_world_height + 50, cam_world_y + cam_world_height + buffer)
                elif side == "left":
                    x = random.uniform(cam_world_x - buffer, cam_world_x - 50)
                    y = random.uniform(cam_world_y - buffer, cam_world_y + cam_world_height + buffer)
                else:  # right
                    x = random.uniform(cam_world_x + cam_world_width + 50, cam_world_x + cam_world_width + buffer)
                    y = random.uniform(cam_world_y - buffer, cam_world_y + cam_world_height + buffer)

                x = max(0, min(x, self.setting.world_width - 50))
                y = max(0, min(y, self.setting.world_height - 70))

                player_world_x = self.direction.rect.centerx
                player_world_y = self.direction.rect.centery
                dx = x - player_world_x
                dy = y - player_world_y
                distance = (dx ** 2 + dy ** 2) ** 0.5

                if distance > 300:
                    break

            self.zombies.add(Zombie(self, x, y))

        # NEW: Spawn a collectible at the start of each level (except level 1)
        if self.level_text.level > 1:
            self._spawn_level_collectible()


    def _spawn_level_collectible(self):
        """Spawns one collectible (either ammo or medkit) randomly on the map."""
        item_type = random.choice(['ammo', 'medkit'])

        # Find a suitable spawn point not too close to the player
        while True:
            x = random.uniform(0, self.setting.world_width)
            y = random.uniform(0, self.setting.world_height)

            player_world_x = self.direction.rect.centerx
            player_world_y = self.direction.rect.centery
            dx = x - player_world_x
            dy = y - player_world_y
            distance = (dx ** 2 + dy ** 2) ** 0.5

            if distance > 400: # Ensure collectible spawns a reasonable distance from player
                break

        self.collectibles.add(Collectibles(self, item_type, x, y))


    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game_state = self.QUIT
            elif event.type == pygame.KEYDOWN:
                if self.game_state == self.MENU or self.game_state == self.MECHANICS:
                    self.game_state = self.menu.handle_event(event, self.game_state)
                elif self.game_state == self.PLAYING:
                    self.check_keydown(event)
                elif self.game_state == self.VICTORY_SCREEN or self.game_state == self.DEFEAT_SCREEN:
                    if event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                        self.game_state = self.QUIT
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.game_state == self.MENU or self.game_state == self.MECHANICS:
                    self.game_state = self.menu.handle_event(event, self.game_state)
                elif self.game_state == self.DEFEAT_SCREEN:
                    self.defeat.handle_event(event)
                elif self.game_state == self.VICTORY_SCREEN:
                    self.victory.handle_event(event)
            elif event.type == pygame.KEYUP:
                if self.game_state == self.PLAYING:
                    self.check_keyup(event)

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and self.game_state == self.PLAYING:
                self.game_state = self.QUIT

    def check_keydown(self, event):
        if event.key == pygame.K_RIGHT:
            self.direction.moving_right = True
            self.direction.animate()
        elif event.key == pygame.K_LEFT:
            self.direction.moving_left = True
            self.direction.animate()
        elif event.key == pygame.K_UP:
            self.direction.moving_up = True
            self.direction.animate()
        elif event.key == pygame.K_DOWN:
            self.direction.moving_down = True
            self.direction.animate()
        elif event.key == pygame.K_q:
            self.game_state = self.QUIT
        elif event.key == pygame.K_PLUS or event.key == pygame.K_KP_PLUS:
            self.camera.set_zoom(self.camera.zoom + 0.1)
        elif event.key == pygame.K_MINUS or event.key == pygame.K_KP_MINUS:
            self.camera.set_zoom(self.camera.zoom - 0.1)
        elif event.key == pygame.K_SPACE:
            self.direction.stop_d()
            self.direction.stop_l()
            self.direction.stop_r()
            self.direction.stop_u()
            self._fire_bullet()

    def check_keyup(self, event):
        if event.key == pygame.K_RIGHT:
            self.direction.moving_right = False
            self.direction.stop_r()
        elif event.key == pygame.K_LEFT:
            self.direction.moving_left = False
            self.direction.stop_l()
        elif event.key == pygame.K_UP:
            self.direction.moving_up = False
            self.direction.stop_u()
        elif event.key == pygame.K_DOWN:
            self.direction.moving_down = False
            self.direction.stop_d()

    def _update_zombies(self, dt):
        now = pygame.time.get_ticks()
        if len(self.zombies) < self.setting.max_zombies and \
           now - self.last_zombie_spawn_time > self.setting.zombie_spawn_interval:
            self._create_zombie()
            self.last_zombie_spawn_time = now

        camera_world_rect = self.camera.get_world_rect()
        despawn_zone_rect = camera_world_rect.inflate(
            self.setting.zombie_despawn_buffer * 2,
            self.setting.zombie_despawn_buffer * 2
        )

        for zombie in self.zombies.sprites():
            zombie.update(self.direction.rect, dt)
            if not despawn_zone_rect.colliderect(zombie.rect):
                self.zombies.remove(zombie)

    def _create_zombie(self):
        """Create a new zombie and add it to the zombies group."""
        effective_width, effective_height = self.camera.get_zoomed_screen_dimensions()
        cam_x = self.camera.offset_x
        cam_y = self.camera.offset_y

        spawn_points = []
        buffer_zone = 100

        spawn_points.append((random.uniform(cam_x - buffer_zone, cam_x - 10),
                                            random.uniform(cam_y - buffer_zone, cam_y + effective_height + buffer_zone)))
        spawn_points.append((random.uniform(cam_x + effective_width + 10, cam_x + effective_width + buffer_zone),
                                            random.uniform(cam_y - buffer_zone, cam_y + effective_height + buffer_zone)))
        spawn_points.append((random.uniform(cam_x - buffer_zone, cam_x + effective_width + buffer_zone),
                                            random.uniform(cam_y - buffer_zone, cam_y - 10)))
        spawn_points.append((random.uniform(cam_x - buffer_zone, cam_x + effective_width + buffer_zone),
                                            random.uniform(cam_y + effective_height + 10, cam_y + effective_height + buffer_zone)))

        valid_spawn_points = [(x, y) for x, y in spawn_points
                              if 0 <= x < self.setting.world_width and 0 <= y < self.setting.world_height]

        if valid_spawn_points:
            spawn_x, spawn_y = random.choice(valid_spawn_points)
            new_zombie = Zombie(self, spawn_x, spawn_y)
            self.zombies.add(new_zombie)
            # Only play roar if not in menu/mechanics (where we might have background music)
            if self.game_state == self.PLAYING:
                self.sound.roar_sfx.play()

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullets group."""
        if self.ammo.current_ammo > 0:
            self.sound.gunshot_sfx.play()
            bullet_direction = self.direction.get_last_direction()
            new_bullet = Bullet(self, bullet_direction)
            self.bullets.add(new_bullet)
            self.ammo.decrease_ammo()
        else: # Play out of ammo sound if no ammo
            self.sound.out_of_ammo_sfx.play()

    def _update_bullets(self, dt):
        """Update bullet positions and remove old bullets."""
        self.bullets.update(dt)
        for bullet in self.bullets.copy():
            if not (0 <= bullet.rect.centerx <= self.setting.world_width and
                    0 <= bullet.rect.centery <= self.setting.world_height):
                self.bullets.remove(bullet)

    def _check_bullet_zombie_collisions(self):
        """Respond to bullet-zombie collisions."""
        collisions = pygame.sprite.groupcollide(self.bullets, self.zombies, True, True)
        for bullet, zombies_hit in collisions.items():
            for zombie in zombies_hit:
                self.score += 10
                # Chance to spawn a collectible when a zombie dies
                if random.random() < self.setting.collectible_spawn_chance:
                    item_type = random.choice(['ammo', 'medkit'])
                    self.collectibles.add(Collectibles(self, item_type, zombie.rect.centerx, zombie.rect.centery))

    def _check_player_collectible_collisions(self):
        """Check for collisions between the player and collectibles."""
        collected_items = pygame.sprite.spritecollide(self.direction, self.collectibles, False)
        for collectible in collected_items:
            collectible.collect() # The collect method will handle removal (kill())


    def update_screen(self):
        """Update elements on the screen, and flip to the new screen."""
        if self.game_state == self.MENU:
            # Menu drawing logic
            self.menu.draw(self.game_state) # Let Menu handle its own drawing
        elif self.game_state == self.MECHANICS:
            # Mechanics drawing logic
            self.menu.draw(self.game_state) # Let Menu handle its own drawing
        elif self.game_state == self.PLAYING:
            self.screen.fill(self.setting.bg_color)
            scaled_game_bg = self.camera.apply_image(self.game_bg_original)
            bg_rect_on_screen = self.camera.apply(pygame.Rect(0, 0, self.setting.world_width, self.setting.world_height))
            self.screen.blit(scaled_game_bg, bg_rect_on_screen.topleft)
            self.level_text.blitme()
            self.direction.blitme(self.camera)
            self.healthbar.draw()
            self.ammo.draw()

            score_font = pygame.font.Font(None, 40)
            score_surface = score_font.render(f"Score: {self.score}", True, (255, 255, 255))
            score_rect = score_surface.get_rect(topleft=(10, 60))
            self.screen.blit(score_surface, score_rect)

            for zombie in self.zombies.sprites():
                zombie.draw(self.camera)
            for bullet in self.bullets.sprites():
                bullet.draw(self.camera)
            for collectible in self.collectibles.sprites(): # Draw collectibles
                collectible.draw(self.camera)
        elif self.game_state == self.VICTORY_SCREEN:
            self.victory.blitme(self.score, self.high_score)

        elif self.game_state == self.DEFEAT_SCREEN:
            self.defeat.blitme(self.score, self.high_score)


        pygame.display.flip()

if __name__ == '__main__':
    main = Main()
    main.run_game()