import sys
import pygame
import game_function as gf
from bullet import Bullet
from settings import Settings
from ship import Ship
from alien import Alien
from gamestats import Gamestats
from button import Button
from score_board import Scoreboard
from pygame.sprite import Group 

def run_game():
    pygame.init()
    pygame.display.set_caption("Alien Invasion")
    ai_settings=Settings()
    screen=pygame.display.set_mode((ai_settings.screen_width,ai_settings.screen_height))
    play_button=Button(ai_settings,screen,"Play")
    ship=Ship(ai_settings,screen)
    bullets=Group()
    aliens=Group()
    gamestats=Gamestats(ai_settings)
    sb=Scoreboard(ai_settings,screen,gamestats)
    gf.create_fleet(ai_settings,screen,ship,aliens)
    while True:
        gf.check_events(gamestats,ai_settings,screen,ship,bullets,play_button,aliens,sb)
        if gamestats.game_active:
            ship.update()
            gf.update_aliens(ai_settings,screen,aliens,bullets,ship,gamestats,sb  )
            gf.update_bullets(ai_settings,screen,ship,bullets,aliens,gamestats,sb)
        gf.update_screen(ai_settings,screen,ship,bullets,aliens,play_button,gamestats,sb)
        
run_game()


    

