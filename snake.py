import pygame as pg
from pygame.sprite import Sprite
from random import choice

class SnakePart(Sprite):
    """This class creates the parts of the Snake."""
    
    def __init__(self, game):
        super().__init__()

        self.screen = game.screen # deffining the screen 
        self.settings = game.settings # deffining the settings 
        
        self.colors = [ # This is a list of colors that can be used.
            (51,204,204),
            (0, 51, 204),
            (255,204,102),
            (0, 204,0),
            (0, 255, 204),
            (102, 255,153),
            (255,0,0),
            (0, 255, 0),
            (0,0, 255),
            (255,255,255),
            (255,255,0)
             ] 

        self.color = choice(self.colors) # picking a random color out of the list
        self.part = pg.Surface((self.settings.snake_part_width, self.settings.snake_part_height))
        self.part.fill(self.color)

        self.dir = 0

    def draw_part(self,surf):
        """The 'draw_part' function gets the pos os the snake part and draws it"""
        surf.blit(self.part, (self.x,self.y))
        self.screen.blit(surf,((self.screen.get_width()//3) +5 , 15))

    def get_pos(self):
        """This function returns the position of the 
        snake part. """
        return [self.x,self.y]
    
    def set_pos(self,x,y):
        self.x =x
        self.y =y

    def set_dir(self, dir):
        """dir should be a number betwean 0 and 3.
        0 = right, 1 = left, 2 = up, 3 = down        """
        if dir:
            self.dir = dir

    def get_dir(self):
        """This func returns the part's current direction."""
        return self.dir


        

         
    
    
        

        






