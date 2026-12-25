import pygame
from pygame.sprite import Sprite

class Laser(Sprite):
    """ Ship laser class """

    def __init__(self, pos, game):
        super().__init__()
        self.game = game
        self.sprites = []
        self.sprites.append (pygame.Surface((1,9))) #(1,9) (5,15))
        for value in range(0, 4):
            self.sprites.append (pygame.image.load(self.game.resource_path(f'assets/graphics/boss_shot/sprite_{value}.png')).convert_alpha())
        self.image = self.sprites[0]
        self.current_sprite = 1
        self.image.fill('white')
        self.rect = self.image.get_rect(center = pos)
        self.y = float(self.rect.y)
    
    def extra_shoot(self):
        self.current_sprite += 0.3
        if self.current_sprite >= len (self.sprites):
            self.current_sprite = 1
        self.image = self.sprites[int(self.current_sprite)]
    
    def update(self):
        # if self.game.s.level == 1:
        #     self.extra_shoot()
        self.y -= self.game.s.laser_speed
        self.rect.y = self.y
        if self.rect.y <= (80 * 0.6):
            self.game.s.active_explosions.append({"pos" : (self.rect.x, self.rect.y), "time" : 100, "hit" : "laser_miss"})
            self.kill()
           
            
    
    