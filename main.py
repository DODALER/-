import pygame
import sys
class Player:
    def __init__(self, x, y, v_x = 0, v_y = 0):
        self.x = x
        self._y = y
        self.v_x = v_x
        self.v_y = v_y
        self.r = 40
        
    @property
    def y(self):
        return self._y
    @y.setter
    def y(self, newy):
        if newy > SCREEN_HEIGHT - 40:
            self._y = SCREEN_HEIGHT - 40
            self.v_y = 0
        else:
            self._y = newy
            
    
   
    
        
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480

white = (255, 255, 255)
black = (0, 0, 0)

    

pygame.init()
pygame.display.set_caption("Simple Pygame Example")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

clock = pygame.time.Clock()
player = Player(200, 200)
while True:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    key_event = pygame.key.get_pressed()
    if key_event[pygame.K_LEFT]:
        player.x -= 1
    if key_event[pygame.K_RIGHT]:
        player.x += 1
    if key_event[pygame.K_UP]:
        player.y -= 1
        
    if key_event[pygame.K_DOWN]:
        player.y += 1
        
    screen.fill(black)
    pygame.draw.circle(screen, white, (int(player.x), int(player.y)), 20)
    pygame.display.update()
    
