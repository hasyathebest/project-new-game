import pygame

pygame.init()

imjload=pygame.image.load("man.jpg")
image=pygame.transform.scale(imjload, (300, 300))
screen=pygame.display.set_mode((500,500))
textsurface=font.render("my first game screen", True, (58,58,58))
done=False

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    screen.blit(image, (100, 100))
    screen.blit(textsurface, (50,50))
    pygame.display.flip()
        

