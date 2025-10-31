import sys
import pygame
import game_functions as gf

from settings import Settings
from ship import Ship

def run_game():
    pygame.init()
    
    #setting up the screen object
    ai_settings = Settings()
    screen = pygame.display.set_mode((ai_settings.screen_width,ai_settings.screen_height))
    pygame.display.set_caption("Alien Invasion")
    
    #set the background color
    bg_color = (ai_settings.bg_color)
    
    #make a ship
    ship = Ship(ai_settings,screen)

    #starting the main loop for the game
    while True:
        """ Looking for keyboard and mouse events """
        gf.check_events(ship)        
        ship.update()
        #redraw the screen using each pass through the loop
        gf.update_screen(ai_settings,screen,ship)

run_game()



