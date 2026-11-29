# import libraries
import pygame
from player import Player
from player2 import Player2
from extras import Bullet
from background import Background
from math import sin, cos, pi

# define variables
TS = 8
WIDTH = (100*TS)
HEIGHT = (80*TS)
SIZE = (WIDTH, HEIGHT)

# create a screen
screen = pygame.display.set_mode(SIZE)

# create a clock
clock = pygame.Clock()

# create bullet group
bullets = pygame.sprite.Group()
bullets2 = pygame.sprite.Group()
# create player
player = Player(110,110, bullets)
player2 = Player2(WIDTH - 128, HEIGHT - 125, bullets2)
# create bullets
bg_new = Background()

# game intro class
img = pygame.image.load('car.png')
img2 = pygame.transform.scale_by(img, 0.45)

title_bg = pygame.Surface(SIZE)
title_bg.blit(img2, (-350,0))

# create font init first
pygame.font.init()
b_font = pygame.font.Font('SB.ttf', 40)
b_font_surf = b_font.render('Press Space to Begin', 1, (141,27,41))
font = pygame.font.Font('SB.ttf', 60)
font_surf = font.render('City Mayhem', 1, (141,27,41))

#create background audio
pygame.mixer.init()
b_song = pygame.mixer.music.load('intense.mp3')
pygame.mixer.music.play(-1)
# create title loop
running = 1
while running:
    # set volume to max
    pygame.mixer.music.set_volume(1.0)
    screen.blit(title_bg, (0,0))
    screen.blit(font_surf, (50,30))
    screen.blit(b_font_surf, (85,525))
    pygame.display.flip()
    events = pygame.event.get()
    for e in events:
        # check keys
        if e.type == pygame.QUIT:
            pygame.quit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                running = 0

        

# create game loop
running = 1
while running:
    # decrease volume of muisc
    pygame.mixer.music.set_volume(0.5)
    # set clock
    clock.tick(60)
    #bg_new.get_bg(screen)
    bg_new.get_bg(screen)
    # draw missile
    for b in bullets:
        b.draw(screen)
        b.update()
    for b2 in bullets2:
        b2.draw(screen)
        b2.update()
    #print(bullets2)
    # draw player
    player.draw(screen)
    player2.draw(screen)
    # check collison
    player.collide(bullets2, screen)
    player2.collide(bullets, screen)
    # flip screen
    pygame.display.flip()
    # get events
    events = pygame.event.get()
    for e in events:
        # check keys
        if e.type == pygame.QUIT:
            running = 0
    # check keys
    player.check_keys()
    player.update()
    player2.check_keys()
    player2.update()
    
    #print(color)
    #print(player.theta)
    # aceleration across the water
    try:
        color = tuple(screen.get_at((player.x, player.y)))
        if color[0] == 41 or color[0] == 131:
            #print(color)
            if player.theta > 90 and player.theta < 270:
                player.x += 3 * cos(player.theta * pi/180)
            if player.theta > 270 or player.theta < 90:
                player.x += 3 * cos(player.theta * pi/180)
            if player.theta > 180 and player.theta < 360:
                player.y += 3 * sin(player.theta * pi/180)
            if player.theta > 0 and player.theta < 180:
                player.y += 3 * sin(player.theta * pi/180)
    except IndexError:
        pass
        #print('error')
    try:
        color = tuple(screen.get_at((player2.x, player2.y)))
        if color[0] == 41 or color[0] == 131:   
            if player2.theta > 90 and player2.theta < 270:
                player2.x += 3 * cos(player2.theta * pi/180)
            if player2.theta > 270 or player2.theta < 90:
                player2.x += 3 * cos(player2.theta * pi/180)
            if player2.theta > 180 and player2.theta < 360:
                player2.y += 3 * sin(player2.theta * pi/180)
            if player2.theta > 0 and player2.theta < 180:
                player2.y += 3 * sin(player2.theta * pi/180)
    except IndexError:
        pass
        #print('error')
        
        
    # create special flag
    special_flag = 0
    # return running and sepcial flag 1
    running, special_flag = player.end_game(running, special_flag)
    # return running and special_flag player 2
    running, special_flag = player2.end_game(running, special_flag)
    
# increase volume of muisc
pygame.mixer.music.set_volume(0.3)
    
if special_flag == 1:    
    # create two possible end game loop
    # create fonts
    font2 = pygame.font.Font('SB.ttf', 75)
    font_surf2 = font2.render('PLAYER 1 WINS', 1, (255,255,255))
    running = 1
    while running:
        screen.blit(title_bg, (0,0))
        screen.blit(font_surf2, (20,250))
        pygame.display.flip()
        events = pygame.event.get()
        for e in events:
            # check keys
            if e.type == pygame.QUIT:
                pygame.quit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    running = 0

if special_flag == 2:                   
    font3 = pygame.font.Font('SB.ttf', 75)
    font_surf3 = font3.render('PLAYER 2 WINS', 1, (255,255,255))
    running = 1
    while running:
        screen.blit(title_bg, (0,0))
        screen.blit(font_surf3, (15,250))
        pygame.display.flip()
        events = pygame.event.get()
        for e in events:
            # check keys
            if e.type == pygame.QUIT:
                pygame.quit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    running = 0
    
            
            
pygame.quit()