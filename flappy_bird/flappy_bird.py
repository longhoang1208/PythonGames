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

    BIRD_W = 50
    BIRD_H = 40
    BIRD_POS = np.array([50, FRAME_HEIGHT//2 - BIRD_H], dtype=np.float64)
    BIRD_VEL = np.array([0, -4], dtype=np.float64)

    FLAP_VEL = -4.5

    GRAVITY = 0.2

    PAUSING = False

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


BIRDS = {
    "blue": {
        "up": "./assets/bluebird-upflap.png",
        "mid": "./assets/bluebird-midflap.png",
        "down": "./assets/bluebird-downflap.png"
    },
    "red": {
        "up": "./assets/redbird-upflap.png",
        "mid": "./assets/redbird-midflap.png",
        "down": "./assets/redbird-downflap.png"
    },
    "yellow": {
        "up": "./assets/yellowbird-upflap.png",
        "mid": "./assets/yellowbird-midflap.png",
        "down": "./assets/yellowbird-downflap.png"
    }
}


class Bird:
    def __init__(self):
        self.pos = CFG.BIRD_POS.copy()
        self.vel = CFG.BIRD_VEL.copy()
        
        self.selected = random.choice(list(BIRDS))
        self.bird_img = BIRDS[self.selected]["mid"]

    def get_pos(self):
        if self.pos[1] < CFG.FRAME_HEIGHT:
            self.vel[1] += CFG.GRAVITY
            self.pos += self.vel

        if self.pos[1] <= 0:
            self.pos[1] = 0
            self.vel[1] = 0
            CFG.TUBE_VEL = 0
            CFG.PAUSING = True

        elif self.pos[1] + CFG.BIRD_H >= CFG.FRAME_HEIGHT:
            self.pos[1] = CFG.FRAME_HEIGHT - CFG.BIRD_H
            CFG.TUBE_VEL = 0
            CFG.PAUSING = True

    def render_bird_img(self, img_path: str):
        img = pygame.image.load(img_path)
        img = pygame.transform.scale(
            img,
            (CFG.BIRD_W, CFG.BIRD_H)
        )
        return img
        
    def render(self, screen):
        self.get_pos()

        if self.vel[1] > 0:
            self.bird_img = BIRDS[self.selected]["up"]
        elif self.vel[1] == 0:
            self.bird_img = BIRDS[self.selected]["mid"]
        else:
            self.bird_img = BIRDS[self.selected]["down"]

        self.bird_img = self.render_bird_img(self.bird_img)

        self.img = screen.blit(
            self.bird_img,
            (self.pos[0], self.pos[1])
        )


def flip_img(
        img: pygame.image,
        flip_x: bool=False,
        flip_y: bool=False
    ):
    return pygame.transform.flip(img, flip_x, flip_y)


def draw_tube(screen, tube_x, tube_h):
    return (
        pygame.draw.rect(
            screen, COL.BLUE,
            (tube_x, 0, CFG.TUBE_W, tube_h)
        ),
        pygame.draw.rect(
            screen, COL.BLUE,
            (
                tube_x,
                tube_h + CFG.TUBE_GAP,
                CFG.TUBE_W,
                CFG.FRAME_HEIGHT - tube_h - CFG.TUBE_GAP
            )
        )
    )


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
        tube1, tube1_inv = draw_tube(screen, tube1_x, tube1_h)
        tube2, tube2_inv = draw_tube(screen, tube2_x, tube2_h)

        # Move tubes
        tube1_x -= CFG.TUBE_VEL
        tube2_x -= CFG.TUBE_VEL

        bird.render(screen)

        # Check collision
        for tube in [tube1, tube1_inv, tube2, tube2_inv]:
            if bird.img.colliderect(tube):
                CFG.PAUSING = True
                CFG.TUBE_VEL = 0

        # Update Score
        if (
            bird.pos[0] - CFG.BIRD_H > tube1_x + CFG.TUBE_W and
            not tube1_pass
        ):
            CFG.SCORE += 1
            tube1_pass = True
        
        if (
            bird.pos[0] - CFG.BIRD_H > tube2_x + CFG.TUBE_W and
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
                ) and not CFG.PAUSING:
                    bird.vel = np.array(
                        [0, CFG.FLAP_VEL],
                        dtype=np.float64
                    )

                if (
                    event.key == pygame.K_UP or
                    event.key == pygame.K_SPACE
                ) and CFG.PAUSING:
                    bird.__init__()
                    CFG.PAUSING = False
                    CFG.PAUSING = False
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