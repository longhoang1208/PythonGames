import pygame
import os
import random


os.chdir(os.path.dirname(os.path.abspath(__file__)))
pygame.init()

class Configurations:
    FRAME_WIDTH  = 550
    FRAME_HEIGHT = 600
    FRAME_RATE   = 60

    bg_day_img = pygame.image.load("./assets/background-day.png")
    bg_day_img = pygame.transform.scale(
        bg_day_img,
        (FRAME_WIDTH, FRAME_HEIGHT)
    )

    base_height = 100
    base_img = pygame.image.load("./assets/base.png")
    base_img = pygame.transform.scale(
        base_img,
        (FRAME_WIDTH, base_height)
    )

    tube_g_img = pygame.image.load("./assets/pipe-green.png")
    tube_r_img = pygame.image.load("./assets/pipe-red.png")

    tube_vel = 3
    tube_width = 50
    tube_heights = [
        _ for _ in range(
            int(FRAME_HEIGHT * 0.2),
            int(FRAME_HEIGHT * 0.8), 5
        )
    ]
    tube_gap = 100

class Colors:
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)

CFG = Configurations()
COL = Colors()


def get_random_tube_height():
    return random.choice(CFG.tube_heights)


def flip_img(
        img: pygame.image,
        flip_x: bool=False,
        flip_y: bool=False
    ):
    return pygame.transform.flip(img, flip_x, flip_y)


def main():
    pygame.display.set_caption("Flappy Bird")
    screen = pygame.display.set_mode((
        CFG.FRAME_WIDTH,
        CFG.FRAME_HEIGHT
    ))
    clock = pygame.time.Clock()

    tube1_x = 0
    tube1_h = get_random_tube_height()

    tube2_x = 200
    tube2_h = get_random_tube_height()

    tube3_x = 400
    tube3_h = get_random_tube_height()

    running = True
    while running:
        clock.tick(CFG.FRAME_RATE)

        screen.blit(CFG.bg_day_img, (0, 0))
        screen.blit(CFG.base_img, (0, CFG.FRAME_HEIGHT - CFG.base_height))

        if tube1_x < -CFG.tube_width:
            tube1_x = CFG.FRAME_WIDTH
            tube1_h = get_random_tube_height()

        if tube2_x < -CFG.tube_width:
            tube2_x = CFG.FRAME_WIDTH
            tube2_h = get_random_tube_height()

        if tube3_x < -CFG.tube_width:
            tube3_x = CFG.FRAME_WIDTH
            tube3_h = get_random_tube_height()

        # Draw tubes
        pygame.draw.rect(
            screen, COL.BLUE,
            (tube1_x, 0, CFG.tube_width, tube1_h)
        )
        pygame.draw.rect(
            screen, COL.BLUE,
            (tube2_x, 0, CFG.tube_width, tube2_h)
        )
        pygame.draw.rect(
            screen, COL.BLUE,
            (tube3_x, 0, CFG.tube_width, tube3_h)
        )

        # Draw tubes INVERSE
        pygame.draw.rect(
            screen, COL.BLUE,
            (
                tube1_x,
                tube1_h + CFG.tube_gap,
                CFG.tube_width,
                CFG.FRAME_HEIGHT - tube1_h - CFG.tube_gap
            )
        )
        pygame.draw.rect(
            screen, COL.BLUE,
            (
                tube2_x,
                tube2_h + CFG.tube_gap,
                CFG.tube_width,
                CFG.FRAME_HEIGHT - tube2_h - CFG.tube_gap
            )
        )
        pygame.draw.rect(
            screen, COL.BLUE,
            (
                tube3_x,
                tube3_h + CFG.tube_gap,
                CFG.tube_width,
                CFG.FRAME_HEIGHT - tube3_h - CFG.tube_gap
            )
        )

        # Move tubes
        tube1_x -= CFG.tube_vel
        tube2_x -= CFG.tube_vel
        tube3_x -= CFG.tube_vel

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        pygame.display.flip()

    pygame.quit()

if __name__=="__main__":
    main()