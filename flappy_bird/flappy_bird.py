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

    BG_DAY_IMG = pygame.image.load("./assets/background-day.png")
    BG_DAY_IMG = pygame.transform.scale(
        BG_DAY_IMG,
        (FRAME_WIDTH, FRAME_HEIGHT)
    )

    BASE_HEIGHT = 100
    BASE_IMG = pygame.image.load("./assets/base.png")
    BASE_IMG = pygame.transform.scale(
        BASE_IMG,
        (FRAME_WIDTH, BASE_HEIGHT)
    )

    TUBE_G_IMG = pygame.image.load("./assets/pipe-green.png")
    TUBE_R_IMG = pygame.image.load("./assets/pipe-red.png")

    TUBE_VEL = 3
    TUBE_W = 50
    TUBE_HEIGHTS = [
        _ for _ in range(
            int(FRAME_HEIGHT * 0.3),
            int(FRAME_HEIGHT * 0.7), 5
        )
    ]
    TUBE_GAP = 120
    TUBE_SPACE = 300

    BIRD_R = 20
    BIRD_POS = np.array([100, FRAME_HEIGHT//2], dtype=np.float64)
    BIRD_VEL = np.array([0, 0], dtype=np.float64)
    
    BIRD_IMG = pygame.image.load("./assets/yellowbird-upflap.png")
    BIRD_IMG = pygame.transform.scale(
        BIRD_IMG,
        (2*BIRD_R + 5, 2*BIRD_R)
    )

    FLAP_VEL = -4.5

    GRAVITY = 0.2

    GAME_OVER = False
    KEY_ENABLED = True

    SCORE = 0
    SCORE_FONT = pygame.font.SysFont("arial", 24)
    SCORE_POS = (30, 30)


class Colors:
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    WHITE = (255, 255, 255)

CFG = Configurations()
COL = Colors()


class Bird:
    def __init__(self):
        self.pos = CFG.BIRD_POS.copy()
        self.vel = CFG.BIRD_VEL.copy()

    def restart(self):
        self.pos = CFG.BIRD_POS.copy()
        self.vel = CFG.BIRD_VEL.copy()

    def get_pos(self):
        if (self.pos[1] + CFG.BIRD_R < CFG.FRAME_HEIGHT):
            self.vel[1] += CFG.GRAVITY
            self.pos += self.vel

        if self.pos[1] - CFG.BIRD_R <= 0:
            self.pos[1] = CFG.BIRD_R
            self.vel[1] = 2
            CFG.TUBE_VEL = 0
            CFG.KEY_ENABLED = False

        elif self.pos[1] + CFG.BIRD_R >= CFG.FRAME_HEIGHT:
            self.pos[1] = CFG.FRAME_HEIGHT - CFG.BIRD_R
            CFG.TUBE_VEL = 0
            CFG.KEY_ENABLED = False
            CFG.GAME_OVER = True


    def render(self, screen):
        self.get_pos()
        
        pygame.draw.circle(
            screen,
            COL.RED,
            self.pos,
            CFG.BIRD_R
        )

        screen.blit(
            CFG.BIRD_IMG,
            (
                self.pos[0] - CFG.BIRD_R - 5,
                self.pos[1] - CFG.BIRD_R
            )
        )


def flip_img(
        img: pygame.image,
        flip_x: bool=False,
        flip_y: bool=False
    ):
    return pygame.transform.flip(img, flip_x, flip_y)


def draw_tube(screen, tube_x, tube_h):
    pygame.draw.rect(
        screen, COL.BLUE,
        (tube_x, 0, CFG.TUBE_W, tube_h)
    )

    pygame.draw.rect(
        screen, COL.BLUE,
        (
            tube_x,
            tube_h + CFG.TUBE_GAP,
            CFG.TUBE_W,
            CFG.FRAME_HEIGHT - tube_h - CFG.TUBE_GAP
        )
    )

    # ========== FILL IMAGE ==========
    # screen.blit(
    #     pygame.transform.scale(
    #         flip_img(CFG.TUBE_G_IMG, flip_y=True),
    #         (CFG.TUBE_W, tube_h)
    #     ), (tube_x, 0)
    # )

    # screen.blit(
    #     pygame.transform.scale(
    #         CFG.TUBE_G_IMG,
    #         (
    #             CFG.TUBE_W,
    #             CFG.FRAME_HEIGHT - tube_h - CFG.TUBE_GAP
    #         )
    #     ),
    #     (tube_x, tube_h + CFG.TUBE_GAP)
    # )


def main():
    pygame.display.set_caption("Flappy Bird")
    screen = pygame.display.set_mode((
        CFG.FRAME_WIDTH,
        CFG.FRAME_HEIGHT
    ))
    clock = pygame.time.Clock()

    tube1_x = CFG.FRAME_WIDTH
    tube1_h = random.choice(CFG.TUBE_HEIGHTS)
    tube1_pass = False

    tube2_x = tube1_x + CFG.TUBE_SPACE
    tube2_h = random.choice(CFG.TUBE_HEIGHTS)
    tube2_pass = False

    bird = Bird()

    running = True
    while running:
        clock.tick(CFG.FRAME_RATE)

        screen.blit(CFG.BG_DAY_IMG, (0, 0))
        screen.blit(CFG.BASE_IMG, (0, CFG.FRAME_HEIGHT - CFG.BASE_HEIGHT))

        # Generate new tubes
        if tube1_x < -CFG.TUBE_W:
            tube1_x = CFG.FRAME_WIDTH
            tube1_h = random.choice(CFG.TUBE_HEIGHTS)
            tube1_pass = False

        if tube2_x < -CFG.TUBE_W:
            tube2_x = CFG.FRAME_WIDTH
            tube2_h = random.choice(CFG.TUBE_HEIGHTS)
            tube2_pass = False

        # Draw tubes
        draw_tube(screen, tube1_x, tube1_h)
        draw_tube(screen, tube2_x, tube2_h)

        # Move tubes
        tube1_x -= CFG.TUBE_VEL
        tube2_x -= CFG.TUBE_VEL

        bird.render(screen)

        # Update Score
        if (
            bird.pos[0] - CFG.BIRD_R > tube1_x + CFG.TUBE_W and
            not tube1_pass
        ):
            CFG.SCORE += 1
            tube1_pass = True
        
        if (
            bird.pos[0] - CFG.BIRD_R > tube2_x + CFG.TUBE_W and
            not tube2_pass
        ):
            CFG.SCORE += 1
            tube2_pass = True

        score_txt = CFG.SCORE_FONT.render(
            f"Score: {CFG.SCORE}",
            True, COL.WHITE
        )
        screen.blit(score_txt, CFG.SCORE_POS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if (
                    event.key == pygame.K_UP or
                    event.key == pygame.K_SPACE
                ) and CFG.KEY_ENABLED:
                    bird.vel = np.array(
                        [0, CFG.FLAP_VEL],
                        dtype=np.float64
                    )

                if (
                    event.key == pygame.K_UP or
                    event.key == pygame.K_SPACE
                ) and CFG.GAME_OVER:
                    bird.restart()
                    CFG.GAME_OVER = False
                    CFG.KEY_ENABLED = True
                    CFG.TUBE_VEL = 3

                    tube1_x = CFG.FRAME_WIDTH
                    tube1_h = random.choice(CFG.TUBE_HEIGHTS)
                    tube1_pass = False

                    tube2_x = tube1_x + CFG.TUBE_SPACE
                    tube2_h = random.choice(CFG.TUBE_HEIGHTS)
                    tube2_pass = False

                    CFG.SCORE = 0

        pygame.display.flip()

    pygame.quit()

if __name__=="__main__":
    main()