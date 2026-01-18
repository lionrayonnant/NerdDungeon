from entities.personnage import Personnage
from entities.arme import Arme
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

class Monstre(Personnage):
    def __init__(self, x, y, pv,sprite_path: str, arme: Arme,nom: int):
        super().__init__(x, y, pv, sprite_path)
        self._nom = nom
        self._arme = arme
        self._vitesse = 3
        self._cooldown = 3000  # ms
        self._last_attack = 0

    def update(self, joueur):
            # se déplacer vers le joueur
            if self._x < joueur._x:
                self._x += self._vitesse
            elif self._x > joueur._x:
                self._x -= self._vitesse

            if self._y < joueur._y:
                self._y += self._vitesse
            elif self._y > joueur._y:
                self._y -= self._vitesse

            # bornes écran
            self._x = max(0, min(SCREEN_WIDTH - self._width, self._x))
            self._y = max(0, min(SCREEN_HEIGHT - self._height, self._y))

    def try_attack(self, target):
        if self.is_alive:
            now = pygame.time.get_ticks()
            if now - self._last_attack >= self._cooldown:
                if self.get_rect().colliderect(target.get_rect()) and target.is_alive():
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