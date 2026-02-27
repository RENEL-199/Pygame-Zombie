# settings.py

class Setting:
    def __init__(self):
        # Screen settings
        self.s_width = 1200
        self.s_height = 800
        self.bg_color = (0, 0, 0) # Black background

        # World settings (larger than screen for scrolling)
        self.world_width = 2000
        self.world_height = 2000

        # Character settings
        self.char_speed = 300 # Pixels per second (adjusted for dt)

        # Zombie settings
        self.zombie_speed = 100 # Pixels per second (adjust as needed)
        self.max_zombies = 5 # Example: max number of zombies
        self.zombie_spawn_interval = 10000 # milliseconds between spawns (e.g., 5 seconds)
        self.zombie_despawn_buffer = 400 # Pixels outside screen view before despawning

        # Bullet settings
        self.bullet_speed = 700 # Pixels per second
        self.bullet_width = 10
        self.bullet_height = 5
        self.bullet_color = (255, 255, 0) # Yellow bullet

        # Ammo settings
        self.initial_ammo = 30  # Starting ammo
        self.max_ammo = 30      # Max ammo capacity

        # Collectible settings (NEW)
        self.collectible_spawn_chance = 0.3 # 30% chance for a collectible to drop after zombie death
        self.ammo_pickup_amount = 20        # Ammo gained per ammo box pickup
        self.medkit_heal_amount = 25        # Health gained per medkit pickup (e.g., 25 points out of 100)
        self.collectible_size = 40          # Size of the collectible icons (width and height)