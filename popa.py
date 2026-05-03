from pygame import *
import random

class GameSprite(sprite.Sprite):
    def __init__(self, img, x, y, w, h, speed):
        super().__init__()
        self.image = transform.scale(image.load(img), (w, h))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

class aple():
    def __init__(self, x, y, size):
        self.image = Surface((size, size))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.size = size
    
    def sluchaino(self, snake_rect, screen_width, screen_height):
        while True:
            x = random.randint(0, screen_width - self.size)
            y = random.randint(0, screen_height - self.size)
            if not snake_rect.colliderect(Rect(x, y, self.size, self.size)):
                self.rect.x = x
                self.rect.y = y
                break

class zmea(GameSprite):
    def __init__(self, x, y, w, h, speed):
        self.image = Surface((w, h))
        self.image.fill((200, 255, 0))  
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
        self.direction = 'RIGHT'  
    
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.direction != 'RIGHT':
            self.direction = 'LEFT'
        if keys[K_RIGHT] and self.direction != 'LEFT':
            self.direction = 'RIGHT'
        if keys[K_UP] and self.direction != 'DOWN':
            self.direction = 'UP'
        if keys[K_DOWN] and self.direction != 'UP':
            self.direction = 'DOWN'
    
    def move(self):
        if self.direction == 'LEFT':
            self.rect.x -= self.speed
        elif self.direction == 'RIGHT':
            self.rect.x += self.speed
        elif self.direction == 'UP':
            self.rect.y -= self.speed
        elif self.direction == 'DOWN':
            self.rect.y += self.speed

windi = display.set_mode((700, 500))
display.set_caption("ГОООООЛ")
background = transform.scale(image.load('karta.png'), (700, 500))
snake = zmea(350, 250, 20, 20, 20)
move = 10
frame = 0
apple = aple(100, 100, 20)
schet = 0

finish = False

nigger = True
clock = time.Clock()
FPS = 60

font.init()
font = font.Font(None, 70)

win = font.render('TI POBEDIL', True, (255,215,0))
net = font.render('TI PROIGRAL', True, (255,0,0))


apple.sluchaino(snake.rect, 700, 500)

while nigger:
    if not finish:
        windi.blit(background, (0, 0))
        windi.blit(snake.image, snake.rect)
        windi.blit(apple.image, apple.rect)
        
        text_schet = font.render('счет: ' + str(schet), True, (0, 0, 0))
        windi.blit(text_schet, (10, 10))
        
        snake.update()
        
        frame += 1
        if frame >= move:
            snake.move() 
            frame = 0
    
        if snake.rect.colliderect(apple.rect):
            schet += 1
            apple.sluchaino(snake.rect, 700, 500)
        
        if snake.rect.x < 0 or snake.rect.x > 700 - 15 or snake.rect.y < 0 or snake.rect.y > 500 - 20:
            finish = True
            windi.blit(net, (200, 200))
        
        if schet >= 10:
            finish = True
            windi.blit(win, (200, 200))

    for e in event.get():
        if e.type == QUIT:
            nigger = False
            
    display.update()
    clock.tick(FPS)