import pygame

class Ship():
    def __init__(self,ai_settings,screen):
        self.screen = screen
        self.ai_settings = ai_settings

        self.image = pygame.image.load('images/rocket.jpg')
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom
        
        #store a decimal value for ship center
        self.center = float(self.rect.centerx) 

        #moving flag
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """ update ship position based on key pressed """
        #update the ships center value not rect
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor
        
        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed_factor
        
        #update rect object from self.center
        self.rect.centerx = self.center

    def blitme(self):
        self.screen.blit(self.image,self.rect)
