import pygame, os, pyautogui, random
pygame.font.init()
pygame.mixer.init() #mixer is used for sound
print(pyautogui.size())
WIDTH, HEIGHT = pyautogui.size()
sw, sh = WIDTH // 12, HEIGHT // 12
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("flappy bird")
ground = pygame.transform.scale(pygame.image.load("images\green.jpg"), (WIDTH * 2, HEIGHT / 4))
bg = pygame.transform.scale(pygame.image.load("images/algebraplaygroumd.webp"), (WIDTH * 2, HEIGHT * 3 / 4))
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
    def update(self, keys):
        if keys[pygame.K_UP]:
            print(self.rect.y)
            # self.rect.move_ip(0,-50)
            self.rect.y -= 20
        if self.rect.top < 0:
            self.rect.top = 0
            


while True:
    screen.blit(bg, (groundpose, 0))
    screen.blit(ground, (groundpose, HEIGHT - HEIGHT / 4))
    
    groundpose -= scroll
    if groundpose <= -WIDTH*1.5:
        groundpose = 0
    
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit(0)
    
    
    pygame.display.update()