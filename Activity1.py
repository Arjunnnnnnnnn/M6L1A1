import pygame
pygame.init()
pygame.display.set_mode((600,600))
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

pygame.display.flip()