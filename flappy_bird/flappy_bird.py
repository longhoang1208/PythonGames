import pygame
import os
import random
import numpy as np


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
            int(FRAME_HEIGHT * 0.3),
            int(FRAME_HEIGHT * 0.7), 5
        )
    ]
    tube_gap = 120

    BIRD_POS = np.array([100, FRAME_HEIGHT//2], dtype=np.float64)
    BIRD_VEL = np.array([0, 0], dtype=np.float64)
    BIRD_R = 20

    FLAP_VEL = -4.5

    GRAVITY = 0.2


class Colors:
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)

CFG = Configurations()
COL = Colors()


class Bird:
    def __init__(self):
        self.pos = CFG.BIRD_POS
        self.vel = CFG.BIRD_VEL

    def get_pos(self):
        if self.pos[1] + CFG.BIRD_R < CFG.FRAME_HEIGHT:
            self.vel[1] += CFG.GRAVITY
            self.pos += self.vel
        else:
            self.pos[1] = CFG.FRAME_HEIGHT - CFG.BIRD_R

    def render(self, screen):
        self.get_pos()
        
        pygame.draw.circle(
            screen,
            COL.RED,
            self.pos,
            CFG.BIRD_R
        )


def flip_img(
        img: pygame.image,
        flip_x: bool=False,
        flip_y: bool=False
    ):
    return pygame.transform.flip(img, flip_x, flip_y)


def draw_tube(screen, tube_x, tube_h):
    pygame.draw.rect(
        screen, COL.BLACK,
        (tube_x, 0, CFG.tube_width, tube_h)
    )

    pygame.draw.rect(
        screen, COL.BLACK,
        (
            tube_x,
            tube_h + CFG.tube_gap,
            CFG.tube_width,
            CFG.FRAME_HEIGHT - tube_h - CFG.tube_gap
        )
    )

    screen.blit(
        pygame.transform.scale(
            flip_img(CFG.tube_g_img, flip_y=True),
            (CFG.tube_width, tube_h)
        ), (tube_x, 0)
    )

    screen.blit(
        pygame.transform.scale(
            CFG.tube_g_img,
            (
                CFG.tube_width,
                CFG.FRAME_HEIGHT - tube_h - CFG.tube_gap
            )
        ),
        (tube_x, tube_h + CFG.tube_gap)
    )


def main():
    pygame.display.set_caption("Flappy Bird")
    screen = pygame.display.set_mode((
        CFG.FRAME_WIDTH,
        CFG.FRAME_HEIGHT
    ))
    clock = pygame.time.Clock()

    tube1_x = 0
    tube1_h = random.choice(CFG.tube_heights)

    tube2_x = 300
    tube2_h = random.choice(CFG.tube_heights)

    bird = Bird()

    running = True
    while running:
        clock.tick(CFG.FRAME_RATE)

        screen.blit(CFG.bg_day_img, (0, 0))
        screen.blit(CFG.base_img, (0, CFG.FRAME_HEIGHT - CFG.base_height))

        if tube1_x < -CFG.tube_width:
            tube1_x = CFG.FRAME_WIDTH
            tube1_h = random.choice(CFG.tube_heights)

        if tube2_x < -CFG.tube_width:
            tube2_x = CFG.FRAME_WIDTH
            tube2_h = random.choice(CFG.tube_heights)

        # Draw tubes
        draw_tube(screen, tube1_x, tube1_h)
        draw_tube(screen, tube2_x, tube2_h)

        # Move tubes
        tube1_x -= CFG.tube_vel
        tube2_x -= CFG.tube_vel

        bird.render(screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if (
                    event.key == pygame.K_UP or
                    event.key == pygame.K_SPACE
                ):
                    bird.vel = np.array([0, CFG.FLAP_VEL], dtype=np.float64)

        pygame.display.flip()

    pygame.quit()

if __name__=="__main__":
    main()