import pygame as pg
from pygame.sprite import Sprite

class Border(Sprite):
    def __init__(self, game):
        super().__init__()
        self.screen = game.screen
        self.settings = game.settings
        
        self.img1 = pg.image.load('data/borders/horizontal_border.png')
        self.img2 = pg.image.load('data/borders/vertical_border.png')
        
    def draw_border(self):
        self.screen.blit(self.img1, (self.screen.get_width()//3, 10))        
        self.screen.blit(self.img1, (self.screen.get_width()//3, self.screen.get_height() -15))
        self.screen.blit(self.img2, (self.screen.get_width()//3, 10))
        self.screen.blit(self.img2, ((self.screen.get_width()//3)*2, 10))
    