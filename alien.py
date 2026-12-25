import pygame
from pygame.sprite import Sprite

class Alien(Sprite):
    """ Alien class """
    
    def __init__(self, color, x, y, game):
        super().__init__()
        
        self.game = game
        file_path = 'assets/graphics/' + color +'/sprite_0.png'
        self.sprites = []
        self.value = 0
        self.sprites.append(pygame.image.load(self.game.resource_path(file_path)).convert_alpha())

        if color == 'red': 
            for value in range (1, 5):
                self.sprites.append(pygame.image.load(self.game.resource_path(f'assets/graphics/red/sprite_{value}.png')).convert_alpha())
            self.value = 100
        elif color == "green": 
            self.sprites.append(pygame.image.load(self.game.resource_path('assets/graphics/green/sprite_1.png')).convert_alpha())
            self.sprites.append(pygame.image.load(self.game.resource_path('assets/graphics/green/sprite_2.png')).convert_alpha())
            self.value = 200
        elif color == "silver": 
            for value in range (1, 5):
                self.sprites.append(pygame.image.load(self.game.resource_path(f'assets/graphics/silver/sprite_{value}.png')).convert_alpha())
            self.value = 300
        
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]
       
        self.rect = self.image.get_rect(topleft = (x, y))
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        
        
    def initial_animation(self):
        if self.game.s.aliens_animation:
            self.current_sprite += 0.05
            if self.current_sprite >= len (self.sprites):
                self.current_sprite = 0
                                                            
            self.image = self.sprites[int(self.current_sprite)]
            self.y += 1.6
            self.rect.y = self.y
            if self.y >= 180:
                self.game.s.aliens_animation = False
                self.game.s.aliens_movement = True
    
    # def movement_one (self, alien_speed):
    #     if self.value == 100 or self.value == 200: 
    #         direction *= -1
    #         self.x += alien_speed * direction 
    #         self.rect.x = self.x

    
    def update(self, direction, alien_speed):
        self.initial_animation()
        if self.game.s.aliens_movement:
            self.current_sprite += 0.02 * alien_speed
            if self.current_sprite >= len (self.sprites):
                    self.current_sprite = 0                
            self.image = self.sprites[int(self.current_sprite)]
            self.x += float(alien_speed) * direction 
            self.rect.x = self.x
       
        
class Extra(Sprite):
    """ Extra alien ship class"""
    
    def __init__(self, side, game):
        super().__init__()
        self.game = game
        self.sprites = []
        for value in range (0, 5):
            self.sprites.append(pygame.image.load(self.game.resource_path(f'assets/graphics/alien_extra/sprite_{value}.png')).convert_alpha())
      
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]
        self.x_pos = self.image.get_width()    
        self.side = ''
        
        if side == 'right':
            self.side = 'right'
            x = self.game.s.screen_width + 50
            self.value = -1
            self.speed = - self.game.s.extra_speed 
        else:
            x = -50
            self.speed = self.game.s.extra_speed
        
        self.rect = self.image.get_rect(topleft = (x, 36))
        self.x = float(self.rect.x)
        self.index  = 1
        self.execute = True
                    
    
    def change_color(self):
        nova_imagem = self.image.copy()
        pygame.transform.threshold(nova_imagem, self.image, self.game.s.extra_color[0], threshold=(0, 0, 0, 0), 
        set_color= (self.game.s.extra_color[self.game.s.color_index]), inverse_set=True)
        self.image = nova_imagem
        
    def update(self):
        if self.execute:
           
            self.current_sprite += 0.2
            if self.current_sprite >= len (self.sprites):
                 self.current_sprite = 0
            self.image = self.sprites[int(self.current_sprite)]
            self.change_color()
            self.x += self.speed
            self.rect.x = self.x
            if self.side == 'right':
                if self.rect.x < -(self.x_pos):
                    self.kill()
            else:
                if self.rect.x > self.game.s.screen_width + self.x_pos:
                    self.kill()
            

class Boss(Sprite):
    """ Boss alien ship class"""
    
    def __init__(self, game):
        super().__init__()
        self.game = game
        self.sprites = []
        for value in range (0, 5):
            self.sprites.append(pygame.transform.scale_by(self.game.extra_sprite.sprites[value], 3.5))
 
        self.current_sprite = 0
        self.image = self.sprites[self.current_sprite]

        self.x_pos = self.image.get_width()
        self.y_pos = self.image.get_height()   
        
        self.rect = self.image.get_rect(center = (self.game.s.screen_width / 2, - 60))
        
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    
    def change_color(self):
        nova_imagem = self.image.copy()
        pygame.transform.threshold(nova_imagem, self.image, self.game.s.extra_color[0], threshold=(0, 0, 0, 0), 
        set_color= (self.game.s.extra_color[self.game.s.color_index]), inverse_set=True)
        self.image = nova_imagem
    
    
    def animation(self):
        self.current_sprite += 0.2
        if self.current_sprite >= len (self.sprites):
                self.current_sprite = 0
        self.image = self.sprites[int(self.current_sprite)]
        self.change_color()
    
    def initial_animation(self):
        if not self.game.s.executed_boss_animation:
            self.animation()
            self.y += 3
            self.rect.y = self.y
            if self.rect.y >= 60:
                self.game.s.executed_boss_animation = True
                self.game.boss_music.play()
                self.game.s.start_boss_update = True

    def move_down(self):
         self.y += 12
         self.rect.y = self.y
         self.game.s.boss_direction *= -1
         self.game.s.boss_speed += self.game.s.boss_speedup_scale
    
    def update(self):
        self.initial_animation()
        if self.game.s.start_boss_update: 
            self.animation()
            self.x += self.game.s.boss_speed * self.game.s.boss_direction
            self.rect.x = self.x
        
            if self.rect.x > self.game.s.screen_width - self.x_pos or self.rect.x <= 0:
                self.move_down()
                
           
           
            
                
            
        
        
    
        
