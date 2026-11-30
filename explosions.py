import pygame
from pygame.sprite import Sprite

class BossExplosion(Sprite):
    """ explosions class"""
    
    def __init__(self, pos, game):
        super().__init__()
        self.game = game
        self.sprites = []
        for value in range (0, 4):
            self.sprites.append(pygame.image.load(self.game.resource_path(f'assets/graphics/boss_explosion/sprite_{value}.png')).convert_alpha())
 
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]

        self.rect = self.image.get_rect(center = pos)

    def change_color(self):
        nova_imagem = self.image.copy()
        pygame.transform.threshold(nova_imagem, self.image, self.game.s.extra_color[0], threshold=(0, 0, 0, 0), 
        set_color= (self.game.s.extra_color[self.game.s.color_index]), inverse_set=True)
        self.image = nova_imagem
    
    def update(self):
        self.current_sprite += 0.1
        if self.current_sprite >= len (self.sprites):
            self.current_sprite = 0
            self.kill()
        self.image = self.sprites[int(self.current_sprite)]
        self.change_color()


class ExtraExplosion(Sprite):
    """ explosions class"""
    
    def __init__(self, pos, game):
        super().__init__()
        self.game = game
        self.sprites = []
        for value in range (0, 4):
            self.sprites.append(pygame.image.load(self.game.resource_path(f'assets/graphics/extra_explosion/sprite_{value}.png')).convert_alpha())
 
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]

        self.rect = self.image.get_rect(center = pos)

    def change_color(self):
        nova_imagem = self.image.copy()
        pygame.transform.threshold(nova_imagem, self.image, self.game.s.extra_color[0], threshold=(0, 0, 0, 0), 
        set_color= (self.game.s.extra_color[self.game.s.color_index]), inverse_set=True)
        self.image = nova_imagem
    
    def update(self):
        self.current_sprite += 0.2
        if self.current_sprite >= len (self.sprites):
            self.current_sprite = 0
            self.kill()
        self.image = self.sprites[int(self.current_sprite)]
        self.change_color()

class AlienExplosion(Sprite):
    """ explosions class"""
    
    def __init__(self, pos, game):
        super().__init__()
        self.game = game
        self.sprites = []
        for value in range (0, 4):
            self.sprites.append(pygame.image.load(self.game.resource_path(f'assets/graphics/alien_explosion/sprite_{value}.png')).convert_alpha())
 
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]
        self.rect = self.image.get_rect(center = pos)
       

    def change_color(self):
        
        if self.game.s.alien_value == 100: color = '#ff0000'
        elif self.game.s.alien_value == 200: color = '#45ea1d'
        elif self.game.s.alien_value == 300: color = '#c2c2c2'
        nova_imagem = self.image.copy()
        pygame.transform.threshold(nova_imagem, self.image, '#ffffff', threshold=(0, 0, 0, 0), 
        set_color= (color), inverse_set=True)
        self.image = nova_imagem
    
    def update(self):
        self.current_sprite += 0.3
        if self.current_sprite >= len (self.sprites):
            self.current_sprite = 0
            self.kill()
        self.image = self.sprites[int(self.current_sprite)]
        self.change_color()


class ShipExplosion(Sprite):
    """ explosions class"""
    
    def __init__(self, pos, game):
        super().__init__()
        self.game = game
        self.sprites = []
        for value in range (0, 4):
            self.sprites.append(pygame.image.load(self.game.resource_path(f'assets/graphics/ship_explosion/sprite_{value}.png')).convert_alpha())
 
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]
        self.rect = self.image.get_rect(center = pos)
    
    def update(self):
        self.current_sprite += 0.2
        if self.current_sprite >= len (self.sprites):
            self.current_sprite = 0
            self.kill()
        self.image = self.sprites[int(self.current_sprite)]
       