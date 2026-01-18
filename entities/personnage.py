from abc import ABC, abstractmethod
import pygame

class Personnage(ABC):
    def __init__(self,x: int,y: int,pv: int, sprite_path: str):
        self._x = x
        self._y = y
        self._pv = pv
        self._width = 48
        self._height = 48

        self._sprite_offset_x = -8
        self._sprite_offset_y = -16
        
        self._image = pygame.image.load(sprite_path).convert_alpha() # transparence png

       # feedback dégâts
        self._hit_flash_time = 150  # ms
        self._last_hit_time = 0

    def update():
        pass

    def draw(self, screen):
        pass

    def get_rect(self):
        return pygame.Rect(self._x, self._y, self._width, self._height)
    
    def take_damage(self, damage: int):
        if (self.is_alive):
            if (self._pv - damage > 0):
                self._pv -= damage
                self._last_hit_time = pygame.time.get_ticks()
            elif (self._pv - damage <= 0):
                self._pv = 0
                self._last_hit_time = pygame.time.get_ticks()
        else:
            pass

    def attack(self, target):
        target.take_damage(self._arme.pa)

    def draw_info(self, screen, font):
        # barre de vie au-dessus du personnage
        pv_text = font.render(f'{self._pv} PV', True, (255, 255, 255))
        arme_pa_text = font.render(f'{self._arme.pa} PA', True, (255, 255, 255))
        screen.blit(pv_text, (self._x - 20, self._y + 20))
        screen.blit(arme_pa_text, (self._x - 20, self._y + 40))
        # points d'attaque si tu veux
        if hasattr(self, '_attaque'):
            atk_text = font.render(f'Atk: {self._attaque}', True, (255, 255, 0))
            screen.blit(atk_text, (self._x, self._y - 40))

    def is_alive(self):
        return True if self._pv > 0 else False