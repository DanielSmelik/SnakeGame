"""A 2 player snake game. Each player controlls a different snake.
The snakes can't grow, when they eat the players get points.
The winner is the player who reaches 500 points first, or 
the player that survives (If your head touches the other 
player's snake's body or the red border you'll lose)."""
    
import sys 
import random
import time
import pygame as pg
from settings import Settings
from border import Border
from snake import SnakePart
from food import Food

class Game():
    """This is this games main class."""
    def __init__(self):
        pg.init()

        self.settings = Settings()

        self.screen = pg.display.set_mode((0, 0), pg.FULLSCREEN) # opening the window on the hole screen.
        pg.display.set_caption("Снаке") 
        self.screen.fill(self.settings.bg_color)
        
        #creting the border.
        self.border = Border(self)
        self.border.draw_border()
        
        # creating the main game surface:
        self.game_surf = pg.Surface((self.screen.get_width()//3 -5,
                                    self.screen.get_height() - 30)) 
        self.game_surf.fill((204,255,255))
        self.screen.blit(self.game_surf, ((self.screen.get_width()//3) +5 , 15))

        # creating snake1.
        self.snake_1 = []
        self.generate_snakes(self.snake_1,
                            self.game_surf.get_height()//2) # generating snake1

        #creating snake2.
        self.snake_2 = []
        self.generate_snakes(self.snake_2, 
                             (self.game_surf.get_height()//2) +60)  # generating snake2

        # setting the defualt directions.
        self.direction1 = "right"
        self.direction2 = "right" 

        self.old_direction1 = None
        self.old_direction2 = None

        # creting the food.
        self.foods = []
        self.generate_foods()
        


        # loding the sound effects.
        pg.mixer.music.load("data/sounds/xp_error.mp3")

        # creating the score variables.
        self.player1_score = 0
        self.player2_score = 0

    def generate_snakes(self, l, y):
        # 'l' should be an empty list, and 'y' an int.
        #This function is used to generate a list
        # of snake parts. 
        x = self.game_surf.get_width()//2 #Centering the snake's x. 
        for snake_part in range(5): # In the begining the snakes are 5 parts long. 
            i = SnakePart(self) 
            i.set_pos(x, y)
            l.append(i)
            x = x-30
      
    def draw_snake1(self):
        #This function draws the snakes.
        if self.direction1 == "right": # If the snakes direction is right:
            for snake_part in self.snake_1: # We have to redraw every part of the snake so there is this loop.
                x,y = snake_part.get_pos()
                if y != self.snake_1[0].get_pos()[1]:
                    if self.old_direction1 =="down":
                        snake_part.set_pos(x, y+1)
                        snake_part.draw_part(self.game_surf)
                    else:
                        snake_part.set_pos(x, y-1)
                        snake_part.draw_part(self.game_surf)
                elif self.old_direction1 != "left":
                    snake_part.set_pos(x+1, y)
                    snake_part.draw_part(self.game_surf)    
                    
        elif self.direction1 == "up":
            for snake_part in self.snake_1:
                x,y = snake_part.get_pos()
                if x != self.snake_1[0].get_pos()[0]:
                    if self.old_direction1 == "right":
                        snake_part.set_pos(x+1,y)
                        snake_part.draw_part(self.game_surf)
                    else:
                        snake_part.set_pos(x-1,y)
                        snake_part.draw_part(self.game_surf)
                elif self.old_direction1 != "down":
                    snake_part.set_pos(x, y-1)
                    snake_part.draw_part(self.game_surf)
        
        elif self.direction1 == "left":
            for snake_part in self.snake_1: 
                 x,y = snake_part.get_pos()
                 if y != self.snake_1[0].get_pos()[1]: 
                     if self.old_direction1 == "up":
                        snake_part.set_pos(x, y-1)
                        snake_part.draw_part(self.game_surf)
                     else:
                        snake_part.set_pos(x, y+1)
                        snake_part.draw_part(self.game_surf)
                 elif self.old_direction1 != "right":
                     snake_part.set_pos(x-1, y)
                     snake_part.draw_part(self.game_surf)

        elif self.direction1 == "down":
            for snake_part in self.snake_1:
                x,y = snake_part.get_pos()
                if x != self.snake_1[0].get_pos()[0]:
                    if self.old_direction1 == "right":
                        snake_part.set_pos(x+1,y)
                        snake_part.draw_part(self.game_surf)
                    else:
                        snake_part.set_pos(x-1,y)
                        snake_part.draw_part(self.game_surf)
                elif self.old_direction1 != "up":
                    snake_part.set_pos(x, y+1)
                    snake_part.draw_part(self.game_surf)

    def draw_snake2(self):
        #This function draws the snakes.
        if self.direction2 == "right": # If the snakes direction is right:
            for snake_part in self.snake_2: # We have to redraw every part of the snake so there is this loop.
                x,y = snake_part.get_pos()
                if y != self.snake_2[0].get_pos()[1]:
                    if self.old_direction2 =="down":
                        snake_part.set_pos(x, y+1)
                        snake_part.draw_part(self.game_surf)
                    else:
                        snake_part.set_pos(x, y-1)
                        snake_part.draw_part(self.game_surf)
                elif self.old_direction2 != "left":
                    snake_part.set_pos(x+1, y)
                    snake_part.draw_part(self.game_surf)    
                    
        elif self.direction2 == "up":
            for snake_part in self.snake_2:
                x,y = snake_part.get_pos()
                if x != self.snake_2[0].get_pos()[0]:
                    if self.old_direction2 == "right":
                        snake_part.set_pos(x+1,y)
                        snake_part.draw_part(self.game_surf)
                    else:
                        snake_part.set_pos(x-1,y)
                        snake_part.draw_part(self.game_surf)
                elif self.old_direction2 != "down":
                    snake_part.set_pos(x, y-1)
                    snake_part.draw_part(self.game_surf)
        
        elif self.direction2 == "left":
            for snake_part in self.snake_2: 
                 x,y = snake_part.get_pos()
                 if y != self.snake_2[0].get_pos()[1]: 
                     if self.old_direction2 == "up":
                        snake_part.set_pos(x, y-1)
                        snake_part.draw_part(self.game_surf)
                     else:
                        snake_part.set_pos(x, y+1)
                        snake_part.draw_part(self.game_surf)
                 elif self.old_direction2 != "right":
                     snake_part.set_pos(x-1, y)
                     snake_part.draw_part(self.game_surf)

        elif self.direction2 == "down":
            for snake_part in self.snake_2:
                x,y = snake_part.get_pos()
                if x != self.snake_2[0].get_pos()[0]:
                    if self.old_direction2 == "right":
                        snake_part.set_pos(x+1,y)
                        snake_part.draw_part(self.game_surf)
                    else:
                        snake_part.set_pos(x-1,y)
                        snake_part.draw_part(self.game_surf)
                elif self.old_direction2 != "up":
                    snake_part.set_pos(x, y+1)
                    snake_part.draw_part(self.game_surf)

    def generate_foods(self):
        for _ in range(15):
            food = Food(self)
            x = random.randint(0, self.game_surf.get_width()-30)
            y = random.randint(0, self.game_surf.get_height()-30)
            #while True:
            #   if [x,y] not in self.food_coords:
            #        food.set_pos(x,y)
            #        break
            #    else:
            #       x = random.randint(0, self.game_surf.get_width()-30)
            #       y = random.randint(0, self.game_surf.get_width()-30)
            if self.foods != []:
               while True:
                    for f in self.foods:
                        if f.get_pos() != [x,y]:
                            pass
                        else:
                            x = random.randint(0, self.game_surf.get_width()-30)
                            y = random.randint(0, self.game_surf.get_height()-30)
                    break

            food.set_pos(x,y)
            self.foods.append(food)

    def draw_foods(self):
        for food in self.foods:
            food.draw_food()

    def on_keyup(self, event):
        """If a key was pressed and unpressed:"""
        if event.key == pg.K_ESCAPE:
            sys.exit()

    def on_keydown(self, event):
        """If a key was pressed:"""
        if event.key == pg.K_RIGHT:
            if self.direction1 !="left":
                self.old_direction1 = self.direction1
                self.direction1 = "right" 
            else:
                pass
        elif event.key == pg.K_LEFT:
            if self.direction1  !="right":
                self.old_direction1 = self.direction1
                self.direction1= "left"
            else:
                pass
        elif event.key == pg.K_UP:
            if self.direction1 != "down":
                self.old_direction1 = self.direction1
                self.direction1 = "up"
            else:
                pass
        elif event.key == pg.K_DOWN:
            if self.direction1 != "up":
                self.old_direction1 = self.direction1
                self.direction1 = "down"
            else:
                pass
        elif event.key == pg.K_d:
            if self.direction2 !="left":
                self.old_direction2 = self.direction2
                self.direction2 = "right" 
            else:
                pass
        elif event.key == pg.K_a:
            if self.direction2  !="right":
                self.old_direction2 = self.direction2
                self.direction2= "left"
            else:
                pass
        elif event.key == pg.K_w:
            if self.direction2 != "down":
                self.old_direction2 = self.direction2
                self.direction2 = "up"
            else:
                pass
        elif event.key == pg.K_s:
            if self.direction2 != "up":
                self.old_direction2 = self.direction2
                self.direction2 = "down" 
            else:
                pass

    def check_events(self):
        """checking the events."""
        for event in pg.event.get():
            if (event.type == pg.QUIT):
                sys.exit()
            elif event.type == pg.KEYUP:
                 self.on_keyup(event)
            elif event.type == pg.KEYDOWN:
                self.on_keydown(event)

    def check_border_collision(self,snake, player, players_keys):
        if (snake[0].get_pos()[0] +30 == 0) or (
            snake[0].get_pos()[0]+30==self.game_surf.get_width()) or (
            snake[0].get_pos()[0] == 0):
            print(f"{player} (The {players_keys} one) Won!!!\n Congrats!!!")
            return True
        elif  (snake[0].get_pos()[1] == 0) or (
            snake[0].get_pos()[1]==self.game_surf.get_height()) or (
                snake[0].get_pos()[1] +30== self.game_surf.get_height()):
            print(f"{player} (The {players_keys} one) Won!!!\t Congrats!!!")
            return True

    def check_food_collision(self, snake, score):
        x,y = snake[0].get_pos();

        x_range = [i for i in range(x-30, x+30)]
        y_range = [i for i in range(y-30, y+30)]

        for food in self.foods:
            if (food.get_pos()[0] in x_range) and (food.get_pos()[1] in y_range):
                score += 50
                self.foods.remove(food)
                self.add_snake_part(snake)

    def add_snake_part(self, snake):
        """This function is called on food collision."""
        new_part = SnakePart(self)
        new_part_x, new_part_y = snake[-1].get_pos()
        if snake == self.snake_1:
            dir = self.direction1
        else:
            dir = self.direction2
        if dir == "right":
            new_part.set_pos(new_part_x -30, new_part_y)
        elif dir == "left":
            new_part.set_pos(new_part_x +30, new_part_y)
        elif dir == "up":
             new_part.set_pos(new_part_x, new_part_y+30)
        elif dir == "down":
            new_part.set_pos(new_part_x, new_part_y-30)
        snake.append(new_part)


    def main_loop(self):
        """This is the games mainloop"""
        while True:
            self.check_events()
            if self.check_border_collision(self.snake_1,"Player 2", "WASD"):
                pg.mixer.music.play()
                pg.time.wait(1500)  
                break
            elif self.check_border_collision(self.snake_2,"Player 1", "Arrows"):
                pg.mixer.music.play()
                pg.time.wait(1500)
                break

            self.check_food_collision(self.snake_1, self.player1_score)
            self.check_food_collision(self.snake_2, self.player2_score)

            if self.foods == []:
                self.generate_foods()
            
            self.game_surf.fill((204,255,255))
            self.screen.fill(self.settings.bg_color)
            self.border.draw_border()
            self.draw_foods()
            self.draw_snake1()
            self.draw_snake2()
            self.screen.blit(self.game_surf,((self.screen.get_width()//3) +5 , 15))
            pg.display.update() 
            pg.time.delay(5)


