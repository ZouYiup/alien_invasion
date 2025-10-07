import sys
import pygame
from bullet import Bullet
from alien import Alien
from time import sleep
def check_events(gamestats,ai_settings,screen,ship,bullets,play_button,aliens,sb):
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            sys.exit()
        check_play_button(event,gamestats,play_button,bullets,aliens,ship,ai_settings,screen,sb)
        check_keydown_events(event,ai_settings,screen,ship,bullets)
        check_keyup_events(event,ship)

def check_play_button(event,gamestats,play_button,bullets,aliens,ship,ai_settings,screen,sb):
    if event.type==pygame.MOUSEBUTTONDOWN:
        mouse_x,mouse_y=pygame.mouse.get_pos()
        if play_button.rect.collidepoint(mouse_x,mouse_y) and not gamestats.game_active:
            pygame.mouse.set_visible(False)
            gamestats.game_active=True
            bullets.empty()
            aliens.empty()
            gamestats.reset_stats()
            sb.prep_level()
            sb.prep_ship()
            create_fleet(ai_settings,screen,ship,aliens)
            center_ship(ship)
            ai_settings.initialize_dynamic_settings()


def check_keydown_events(event,ai_settings,screen,ship,bullets):
    if event.type==pygame.KEYDOWN:
        if event.key==pygame.K_RIGHT:
            ship.moving_right=True
        elif event.key==pygame.K_LEFT:
            ship.moving_left=True
        fire_bullet(event,ai_settings,screen,ship,bullets)   

def fire_bullet(event,ai_settings,screen,ship,bullets):
    if event.key==pygame.K_SPACE and len(bullets)<ai_settings.bullet_allowed:
        new_bullet=Bullet(ai_settings,screen,ship)
        bullets.add(new_bullet)
    
def check_keyup_events(event,ship):
    if event.type==pygame.KEYUP:
        if event.key==pygame.K_RIGHT:
            ship.moving_right=False
        elif event.key==pygame.K_LEFT:
            ship.moving_left=False

def update_screen(ai_settings,screen,ship,bullets,aliens,play_button,gamestats,sb):
    screen.fill(ai_settings.bg_color)
    ship.blitme()
    for bullet in bullets:
        bullet.draw_bullet()
    aliens.draw(screen)
    sb.show_score()
    if not gamestats.game_active:
        play_button.draw_button()
    pygame.display.flip()

def update_bullets(ai_settings,screen,ship,bullets,aliens,gamestats,sb):
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.top<0:
            bullets.remove(bullet)
    check_collision(ai_settings,screen,ship,bullets,aliens,gamestats,sb)

def check_collision(ai_settings,screen,ship,bullets,aliens,gamestats,sb):
    collisions=pygame.sprite.groupcollide(bullets,aliens,False,True)
    for key in collisions.keys():
        gamestats.score+=1
        sb.prep_score()
    if len(aliens)==0:
        bullets.empty()
        gamestats.level+=1
        sb.prep_level()
        create_fleet(ai_settings,screen,ship,aliens)
        ai_settings.increase_speed()

def get_number_alien_x(ai_settings,alien_width):
    available_space=ai_settings.screen_width-2*alien_width
    number_alien_x=available_space//(4*alien_width)
    return number_alien_x

def get_number_rows(ai_settings,ship_height,alien_height):
    available_space_y=(ai_settings.screen_height)-(3*alien_height)-ship_height
    number_rows=available_space_y//(2*alien_height)
    return number_rows

def create_alien(ai_settings,screen,aliens,alien_number,row_number):
    alien=Alien(ai_settings,screen)
    alien_width=alien.rect.width
    alien_height=alien.rect.height
    alien.x=alien_width+2*alien_width*alien_number
    alien.rect.x=alien.x
    alien.rect.y=alien.rect.height+2*alien_height*row_number
    aliens.add(alien)

def create_fleet(ai_settings,screen,ship,aliens):
    alien=Alien(ai_settings,screen)
    number_alien_x=get_number_alien_x(ai_settings,alien.rect.width)
    number_rows=get_number_rows(ai_settings,ship.rect.height,alien.rect.height)
    for row_number in range(number_rows):        
        for alien_number in range(number_alien_x):
            create_alien(ai_settings,screen,aliens,alien_number,row_number)

def check_edge(ai_settings,aliens):
    for alien in aliens:
        if alien.rect.right>=ai_settings.screen_width:
            return True
        elif alien.rect.left<=0:
            return True
        
def change_direction(ai_settings,aliens):
    if check_edge(ai_settings,aliens):
        for alien in aliens:
            alien.rect.y+=ai_settings.alien_y_speed
        ai_settings.alien_direction=-ai_settings.alien_direction

def ship_hit(ai_settings,screen,aliens,bullets,ship,gamestats,sb):
    if gamestats.ships_left>=1:    
        gamestats.ships_left-=1
        aliens.empty()
        bullets.empty()
        create_fleet(ai_settings,screen,ship,aliens)
        center_ship(ship)
        sb.prep_ship()
        sleep(1)
    else:
       pygame.mouse.set_visible(True) 
       gamestats.game_active=False
       check_high_score(gamestats,sb)
        


def update_aliens(ai_settings,screen,aliens,bullets,ship,gamestats,sb):
    change_direction(ai_settings,aliens)
    aliens.update()

    if pygame.sprite.spritecollideany(ship,aliens):
        ship_hit(ai_settings,screen,aliens,bullets,ship,gamestats,sb)
    check_aliens_bottom(ai_settings,gamestats,aliens,ship,bullets,screen,sb)

def check_aliens_bottom(ai_settings,gamestats,aliens,ship,bullets,screen,sb):
    for alien in aliens:
        if alien.rect.bottom>=ship.screen_rect.bottom+30:
            ship_hit(ai_settings,screen,aliens,bullets,ship,gamestats,sb)
            sb.prep_ship()

def center_ship(ship):
    ship.center=ship.screen_rect.centerx

def check_high_score(gamestats,sb):
    if gamestats.score>gamestats.high_score:
        gamestats.high_score=gamestats.score
        sb.prep_high_score()







    
