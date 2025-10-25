import pygame, os, pyautogui, random
pygame.font.init()
pygame.mixer.init() #mixer is used for sound
print(pyautogui.size())
WIDTH, HEIGHT = pyautogui.size()
sw, sh = WIDTH // 12, HEIGHT // 12
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("flappy bird")
ground = pygame.transform.scale(pygame.image.load("flappybord-assets-main\ground.png"), (WIDTH * 1.5, HEIGHT / 4))
bg = pygame.transform.scale(pygame.image.load("flappybord-assets-main/bg.png"), (WIDTH * 1.5, HEIGHT * 3 / 4))
groundpose = 0
scroll = 4

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.images = []
        for i in range(3):
            self.images.append(pygame.image.load(f'flappybord-assets-main/bird{i + 1}.png'))
            
        self.image = self.images[0]
        self.rect = self.image.get_rect()
        self.index = 0
        self.counter = 0
        self.rect.y = HEIGHT / 2
        self.rect.x = 60
    def update(self, keys):
        self.image = self.images[self.index]
        self.counter += 1
        print(self.index)
        flap_cooldown = 20
        if self.counter > flap_cooldown:
            self.counter = 0
            if self.index < 3:
                self.index += 1
            if self.index == 3:
                self.index = 0
        if keys[pygame.K_UP]:
            # print(self.rect.y)
            # self.rect.move_ip(0,-50)
            self.rect.y -= 20
        if self.rect.top < 0:
            self.rect.top = 0
    
group = pygame.sprite.Group()
flappy = Bird()
group.add(flappy)



while True:
    screen.blit(bg, (groundpose, 0))
    screen.blit(ground, (groundpose, HEIGHT - HEIGHT / 4))
    group.draw(screen)
    flappy.rect.y += 1
    keys = pygame.key.get_pressed()
    
    flappy.update(keys)
    
    groundpose -= scroll
    if groundpose <= -400:
        groundpose = 0
    
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit(0)
    
    
    pygame.display.update()