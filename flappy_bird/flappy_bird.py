import pygame
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
pygame.init()

class Configurations:
    FRAME_WIDTH  = 400
    FRAME_HEIGHT = 600

    bg_day_img = pygame.image.load("assets/background-day.png")
    bg_day_img = pygame.transform.scale(bg_day_img, (FRAME_WIDTH, FRAME_HEIGHT))

    base_height = 100
    base_img = pygame.image.load("assets/base.png")
    base_img = pygame.transform.scale(base_img, (FRAME_WIDTH, base_height))

CFG = Configurations()


def main():
    screen = pygame.display.set_mode((CFG.FRAME_WIDTH, CFG.FRAME_HEIGHT))

    running = True
    while running:
        screen.blit(CFG.bg_day_img, (0, 0))
        screen.blit(CFG.base_img, (0, CFG.FRAME_HEIGHT - CFG.base_height))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()

    pygame.quit()

if __name__=="__main__":
    main()