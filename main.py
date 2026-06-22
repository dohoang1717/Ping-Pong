from pygame import *
from time import sleep
from random import random

win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Ping Pong")
background = transform.scale(image.load("background.webp"), (win_width, win_height))

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, width, height, color=None):
        super().__init__()
        if player_image:
            self.image = transform.scale(image.load(player_image), (width, height))
        else:
            self.image = Surface((width, height))
            self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y 
        self.speed = player_speed

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def control_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - self.rect.height:
            self.rect.y += self.speed   

    def control_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - self.rect.height:
            self.rect.y += self.speed 

    
player1 = Player(None, 10, 170, 5, 50, 150, (0, 255, 0))
player2 = Player(None, 640, 170, 5, 50, 150, (0, 0, 255))
ball = GameSprite('ball.png', 350, 250, 2, 50, 50, None)

speed_x = 5
speed_y = 5

score1 = 0
score2 = 0

font.init()
font = font.Font(None, 50)
win1 = font.render('PLAYER 1 WIN !', True, (225, 0, 0))
win2 = font.render('PLAYER 2 WIN !', True, (225, 0, 0))

game = True
finish = False
clock = time.Clock()
FPS = 60


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.blit(background, (0, 0))
        player1.control_l()
        player2.control_r()
        ball.rect.x += speed_x
        ball.rect.y += speed_y
        score_text1 = font.render(str(score1), True, (255, 255, 255))
        score_text2 = font.render(str(score2), True, (255, 255, 255))
        window.blit(score_text1, (20, 20))
        window.blit(score_text2, (650, 20)) 

        if sprite.collide_rect(player1, ball)  or sprite.collide_rect(player2, ball):
            speed_x *= -1

        if ball.rect.y > win_height - ball.rect.height or ball.rect.y <0:
            speed_y *= -1

        if ball.rect.x < 0:
            score2 += 1
            window.blit(score_text1, (20, 20))
            sleep(2)
            ball.rect.x = 350
            ball.rect.y = 250
            speed_x *= random()

        if score2 >= 5:
            finish = True 
            window.blit(win2, (200, 200))

        if ball.rect.x > win_width - 50:
            score1 += 1
            window.blit(score_text2, (20, 20))
            sleep(2)
            ball.rect.x = 350
            ball.rect.y = 250
            speed_x *= random()

        if score1 >= 5:
            finish = True
            window.blit(win1, (200, 200)) 

        player1.reset()
        player2.reset()
        ball.reset()

    display.update()
    clock.tick(FPS)            
     

