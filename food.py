import pygame as pg
from pygame.sprite import Sprite
from random import choice, randint

class Food(Sprite):
    """This class will be the food object."""
    def __init__(self,game):
        super().__init__()
        self.screen = game.screen
        self.surf = game.game_surf
        self.img_list = [
            "data/foods/burger.png",
            "data/foods/donat.png",
            "data/foods/ice_cream1.png",
            "data/foods/ice_cream2.png",
            "data/foods/hot_dog.png",
            "data/foods/tartiliya.png",
            "data/foods/chips.png"
            ]
        self.img = pg.image.load(choice(self.img_list))

    def draw_food(self):
        self.surf.blit(self.img, (self.x,self.y))
    
    def set_pos(self,x,y):
        self.x, self.y = x,y
    
    def get_pos(self):
        if self.x and self.y:
            return [self.x, self.y]
        else:
            return None
       





