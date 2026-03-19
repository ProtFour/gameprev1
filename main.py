#import stuff
import pygame
import sys
#-----------------------------------------

#setup
WIDTH,HEIGHT = 1000,600
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("game window")
clock = pygame.time.Clock()

pygame.mixer.init()

pygame.mixer.music.load('level1music.mp3') 
pygame.mixer.music.play(-1)
#-----------------------------------------

#define variables
#position
x = 0
playerY = 0
groundY = 500

#velocity
jumpHeight = 14
maxDownVelocity = -24
playerYVelocity = 0
gravity = 0.75
speed = 7

#other
running = True
keys = pygame.key.get_pressed()
#-----------------------------------------

#define levels
level1 = [[2,0,900],
          [2,0,1600],
          [1,100,1900],
          [2,0,2300],
          [2,0,2600],
          [2,0,2650],
          [1,0,2700],
          [2,0,2750],
          [2,0,2800],
          [2,0,2850],
          [2,0,2900],
          [1,0,2950],[1,50,2950],
          [2,0,3000],
          [2,0,3050],
          [2,0,3100],
          [2,0,3150],
          [1,0,3200],[1,50,3200],[1,100,3200],
          [2,0,3700],
          [1,0,4100],
          [1,0,4150],
          [1,0,4200],
          [1,0,4250],[2,50,4250],
          [1,0,4300],
          [1,0,4350],
          [1,0,4400],]
#-----------------------------------------

#define objects
class Player:
    def __init__(self,x,playerY,speed,jumpHeight,maxDownVelocity,gravity,groundY,playerYVelocity):

        self.x = x
        self.playerY = playerY
        self.playerYVelocity = playerYVelocity

        self.speed = speed
        self.jumpHeight = jumpHeight
        self.maxDownVelocity = maxDownVelocity
        self.gravity = gravity
        self.groundY = groundY

        self.rect = pygame.Rect(200, self.playerY, 50, 50)

    def draw(self):
        pygame.draw.rect(screen,(255,255,255),(200,self.playerY,50,50))
    
    def pGravity(self):
        if self.playerY < self.groundY:
            if self.playerYVelocity < self.maxDownVelocity:
                self.playerYVelocity += self.gravity

        self.playerY += self.playerYVelocity
        
        if self.playerY > self.groundY:
            self.playerYVelocity = 0
            self.playerY = self.groundY

        self.rect.y = self.playerY 

    def resetMomentum(self):
        self.playerYVelocity = 0
        self.playerY += -0

player = Player(x, playerY, speed, jumpHeight, 15, gravity, groundY, playerYVelocity)

class Box:
    def __init__(self,type,y,x):
        self.x = x
        self.y = y
        self.type = type
    
    def draw(self):
        if self.type == 1:
            pygame.draw.rect(screen,(0,255,0),(self.x - x,groundY - self.y,50,50))

class Spike:
    def __init__(self, type, y, x):
        self.x = x
        self.y = y
        self.type = type
        self.rect = pygame.Rect(self.x, groundY - self.y, 30, 30)

    def draw(self):
        screen_x = self.x - x
        screen_y = groundY - self.y
        points = [(screen_x, screen_y + 50), (screen_x + 25, screen_y), (screen_x + 50, screen_y + 50)]
        pygame.draw.polygon(screen, (255, 0, 0), points)
        self.rect.x = screen_x
        self.rect.y = screen_y

objects = []

for i in level1:
    if i[0] == 1:
        objects.append(Box(i[0],i[1],i[2]))
    if i[0] == 2:
        objects.append(Spike(i[0],i[1],i[2]))

#-----------------------------------------
# fat banana

#-----------------------------------------

# loop
while running:
    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # update variables
    x += speed
    print(x)

    # clear canvas
    screen.fill((0,0,0))

    # player functions
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP]:
        if player.playerY >= player.groundY:
            player.playerYVelocity = -player.jumpHeight

    # draw player
    player.pGravity()
    player.draw()

    # draw objects
    
    for i in objects:
        i.draw()

        if isinstance(i, Spike):
            if player.rect.colliderect(i.rect):
                x = 0 
                player.playerY = 500
                player.playerYVelocity = 0
                pygame.mixer.music.play() 

        elif isinstance(i, Box):
            boxRect = pygame.Rect(i.x - x, groundY - i.y, 50, 50)
            
            if player.rect.colliderect(boxRect):
                if player.playerYVelocity >= 0 and player.rect.bottom <= boxRect.top + 20:
                    player.playerY = boxRect.top - player.rect.height
                    player.playerYVelocity = 0
                    player.rect.y = player.playerY 
                    if keys[pygame.K_UP]:
                        player.playerYVelocity = -player.jumpHeight
                
                elif player.playerYVelocity < 0 and player.rect.top >= boxRect.bottom - 20:
                    player.playerY = boxRect.bottom
                    player.playerYVelocity = 0 
                    player.rect.y = player.playerY

                else:
                    x = 0
                    player.playerY = 500
                    player.playerYVelocity = 0
                    pygame.mixer.music.play()

    # update display
    pygame.display.update()
    clock.tick(60)
    

#end
pygame.quit()
sys.exit()
