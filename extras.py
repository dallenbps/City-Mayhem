import pygame
from math import sin, cos, pi, atan2

# create ship class
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, theta, num):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.theta = theta
        self.speed = 4
        self.num = num
        if self.num == 1:
            self.fp = r"bulletRed1.png"
        elif self.num == 2:
            self.fp = r"bulletGreen1.png"
        self.ss = pygame.image.load(self.fp)
        self.image = pygame.Surface((8, 20), pygame.SRCALPHA)
        self.image.blit(self.ss, (0,0))
        self.image_copy = self.image
        self.rect = self.image_copy.get_rect()
        #update first missile
        self.update()
        # add time
        self.t = 0
        self.shoot_delay = 1000
        
        
        
    def draw(self, screen):
        if self.theta >= 315 or self.theta < 45:
            self.rect.center = (self.x+4, self.y+4)
            screen.blit(self.image_copy, self.rect)
        if self.theta >= 45 and self.theta < 135:
            self.rect.center = (self.x+4, self.y+4)
            screen.blit(self.image_copy, self.rect)
        if self.theta >= 135 and self.theta < 225:
            self.rect.center = (self.x+4, self.y+4)
            screen.blit(self.image_copy, self.rect)
        if self.theta >= 225 and self.theta < 315:
            self.rect.center = (self.x+4, self.y+4)
            screen.blit(self.image_copy, self.rect)
        #print(self.rect.center)

            
            
    def update(self):
        self.x += (self.speed * cos(self.theta*pi/180))
        self.y -= (self.speed * sin(-self.theta*pi/180))
        self.image_copy = pygame.transform.rotozoom(self.image, ((-self.theta) - 90), 0.5)
        self.rect = self.image_copy.get_rect()
        self.rect.center = (self.x, self.y)
        if self.x > 800 or self.x < 0:
            self.kill()
        if self.y > 800 or self.y < 0:
            self.kill()
            
