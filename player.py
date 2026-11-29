# import libraries
import pygame
from math import sin, cos, pi, atan2
from extras import Bullet
from time import sleep

# create class
class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, bullets):
        # init sprite
        pygame.sprite.Sprite.__init__(self)
        # define variables
        self.x = x
        self.y = y
        self.theta = 0
        self.speed = 0
        self.bullet = bullets
        self.num = 1
        self.t_shot = 0
        self.shoot_delay = 100
        self.flag = False
        self.flag2 = False
        
        
    #car right orientation
        # car back
        self.fp_back_r = r"City\Tiles\tile_0277.png"
        self.cbr = pygame.image.load(self.fp_back_r)
        
        # car front
        self.fp_front_r = r"City\Tiles\tile_0278.png"
        self.cfr = pygame.image.load(self.fp_front_r)
        
        # create car image and rect
        self.car_r = pygame.Surface((16,8), pygame.SRCALPHA)
        self.car_r.blit(self.cbr, (0,0), (0,0,8,8))
        self.car_r.blit(self.cfr, (8,0), (0,0,8,8))
        self.car_r_og = pygame.transform.rotozoom(self.car_r, self.theta, 1)
        self.car_r_rect = self.car_r_og.get_rect()
        self.rect = self.car_r_rect
        self.rect.center = (self.x, self.y)
        
        
    # car left orientation
        self.fp_back_l = r"City\Tiles\tile_0275.png"
        self.cbl = pygame.image.load(self.fp_back_l)
        
        # car front
        self.fp_front_l = r"City\Tiles\tile_0276.png"
        self.cfl = pygame.image.load(self.fp_front_l)
        
        # create car image and rect
        self.car_l = pygame.Surface((16,8), pygame.SRCALPHA)
        self.car_l.blit(self.cbl, (0,0), (0,0,8,8))
        self.car_l.blit(self.cfl, (8,0), (0,0,8,8))
        self.car_l_og = pygame.transform.rotozoom(self.car_l, self.theta, 1)
        self.car_l_rect = self.car_l_og.get_rect()
        self.rect.center = (self.x, self.y)
        
        
    # car down orientation
        self.fp_back_d = r"City\Tiles\tile_0327.png"
        self.cbd = pygame.image.load(self.fp_back_d)
        
        # car front
        self.fp_front_d = r"City\Tiles\tile_0351.png"
        self.cfd = pygame.image.load(self.fp_front_d)
        
        # create car image and rect
        self.car_d = pygame.Surface((8,16), pygame.SRCALPHA)
        self.car_d.blit(self.cbd, (0,0), (0,0,8,8))
        self.car_d.blit(self.cfd, (0,8), (0,0,8,8))
        self.car_d_og = pygame.transform.rotozoom(self.car_d, self.theta, 1)
        self.car_d_rect = self.car_d_og.get_rect()
        self.rect.center = (self.x, self.y)
        
        
    # car up orientation
        self.fp_back_u = r"City\Tiles\tile_0279.png"
        self.cbu = pygame.image.load(self.fp_back_u)
        
        # car front
        self.fp_front_u = r"City\Tiles\tile_0303.png"
        self.cfu = pygame.image.load(self.fp_front_u)
        
        # create car image anu rect
        self.car_u = pygame.Surface((8,16), pygame.SRCALPHA)
        self.car_u.blit(self.cbu, (0,0), (0,0,8,8))
        self.car_u.blit(self.cfu, (0,8), (0,0,8,8))
        self.car_u_og = pygame.transform.rotozoom(self.car_u, self.theta, 1)
        self.car_u_rect = self.car_u_og.get_rect()
        self.rect.center = (self.x, self.y)
        
        
        #self.player_l
        #self.player_u
        #self.player_d

    def draw(self, screen):
        # draw back
                # draw back
        if self.flag:
            screen.blit(self.expl_cp, (self.expl_cr))
        else:
            if self.theta >= 315 or self.theta < 45:
                screen.blit(self.car_r_og, (self.x, self.y))
                self.rect = self.car_r_rect
                self.rect.center = (self.x, self.y)
            if self.theta >= 45 and self.theta < 135:
                screen.blit(self.car_d_og, (self.x, self.y))
                self.rect = self.car_d_rect
                self.rect.center = (self.x, self.y)
            if self.theta >= 135 and self.theta < 225:
                screen.blit(self.car_l_og, (self.x, self.y))
                self.rect = self.car_l_rect
                self.rect.center = (self.x, self.y)
            if self.theta >= 225 and self.theta < 315:
                screen.blit(self.car_u_og, (self.x, self.y))
                self.rect = self.car_u_rect
                self.rect.center = (self.x, self.y)
            #print(self.rect.center)

        
    def check_keys(self):
        # create key down if statement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            if self.speed <= 2:
                self.speed += 0.02
        if keys[pygame.K_DOWN]:
            if self.speed >= -2:
                self.speed -= 0.02
        # have the car slow down if not pressing the key
        if keys[pygame.K_UP] == False and keys[pygame.K_DOWN] == False:
            if self.speed > 0:
                self.speed -= 0.02
            elif self.speed < 0:
                self.speed += 0.02
        # turn the car
        if keys[pygame.K_RIGHT]:
            self.theta += 3
            #print(self.theta)
        if keys[pygame.K_LEFT]:
            self.theta -= 3
        # shoot bullets
        # add timer
        
        t_now = pygame.time.get_ticks()
        if len(self.bullet) > 4:
            pass
        elif t_now - self.t_shot > self.shoot_delay:
            self.t_shot = t_now
            if keys[pygame.K_SPACE]:
                bullet = Bullet(self.x, self.y, self.theta, self.num)
                self.bullet.add(bullet)
                ##print(len(self.bullet))
            
    def update(self):
        if self.x > 816:
            self.x = 816
        if self.x < -16:
            self.x = -16
        if self.y > 816:
            self.y = 816
        if self.y < -16:
            self.y = -16
        self.x += (self.speed * cos(self.theta*pi/180))
        self.y += (self.speed * sin(self.theta*pi/180))
        ##print(self.theta)
        # adjust self.theta to always be between 0 and 360
        if self.theta >= 360:
            self.theta -= 360
        if self.theta <= 0:
            self.theta += 360
        # adjust angle of player
        if self.theta >= 315 or self.theta < 45:
            self.car_r_og = pygame.transform.rotozoom(self.car_r, -self.theta, 1)
        # adjust angle of player
        if self.theta < 315 or self.theta >= 135:
            self.car_l_og = pygame.transform.rotozoom(self.car_l, -(self.theta-180), 1)
        # adjust angle down
        if self.theta >= 45 and self.theta <= 135:
            self.car_d_og = pygame.transform.rotozoom(self.car_d, -(self.theta-90), 1)
        if self.theta >= 225 and self.theta < 315:
            self.car_u_og = pygame.transform.rotozoom(self.car_d, -(self.theta-90), 1)
            
    def collide(self, bullets, screen):
        player_hit = pygame.sprite.spritecollide(self, bullets, 1)
        if player_hit:
            ### make explosion delay
            explode_time = pygame.time.get_ticks()
            # create fp
            expl_fp = r"onlyObjects_retina.png"
            # create explosion tile_sheet
            # <SubTexture name="explosion1.png" x="0" y="652" width="120" height="120"/>
            expl_sheet = pygame.image.load(expl_fp)
            # explosion surface
            expl = pygame.Surface((120,120), pygame.SRCALPHA)
            # make expl rect
            expl_r = expl.get_rect()
            expl.blit(expl_sheet, (0,0), (0, 652, 120, 120))
            # shrink explpsion
            self.expl_cp = pygame.transform.rotozoom(expl, 0, 0.25)
            self.expl_cr = self.expl_cp.get_rect()
            # set rcet center to the center of the car
            self.expl_cr.center = (self.x+10, self.y+6)
            # make player velocity 0
            self.speed = 0
            # blit explosion
            screen.blit(self.expl_cp, (self.expl_cr))
            self.start = pygame.time.get_ticks()
            self.flag = True
            self.flag2 = True
            
    def end_game(self, running, special_flag):
        delay = 500
        if self.flag2:
            self.now = pygame.time.get_ticks()
            if self.now - self.start >= delay:
                running = 0
                special_flag = 2
        return running, special_flag