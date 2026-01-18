from entities.personnage import Personnage
from entities.arme import Arme
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

class Joueur(Personnage):
    def __init__(self, x: int, y: int, pv: int,sprite_path: str, arme: Arme, nom: str):
        super().__init__(x, y, pv, sprite_path)
        self._nom = nom
        self._arme = arme
        self._vitesse = 5  # pixels par frame
        self._cooldown = 500  # ms
        self._last_attack = 0
    
    def update(self, keys):
        # déplacement horizontal
        if keys[pygame.K_LEFT]:
            self._x -= self._vitesse
        if keys[pygame.K_RIGHT]:
            self._x += self._vitesse

        # déplacement vertical
        if keys[pygame.K_UP]:
            self._y -= self._vitesse
        if keys[pygame.K_DOWN]:
            self._y += self._vitesse

        self._x = max(0, min(SCREEN_WIDTH - self._width, self._x))
        self._y = max(0, min(SCREEN_HEIGHT - self._height, self._y))

    def try_attack(self, target):
        if self.is_alive:
            now = pygame.time.get_ticks()
            if now - self._last_attack >= self._cooldown:
                if self.get_rect().colliderect(target.get_rect()) and target.is_alive() == True:
                    self.attack(target)
                    self._last_attack = now
        else:
            pass

    def draw(self, screen):
        now = pygame.time.get_ticks()

        if now - self._last_hit_time < self._hit_flash_time:
            flash = self._image.copy()
            flash.fill((255, 255, 255, 255), special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(flash, (self._x, self._y))
        else:
            screen.blit(self._image, (self._x + self._sprite_offset_x, self._y + self._sprite_offset_y))