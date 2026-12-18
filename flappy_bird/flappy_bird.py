import pygame
import os
import random
import numpy as np


os.chdir(os.path.dirname(os.path.abspath(__file__)))
pygame.init()

class Configurations:
    def __init__(self):
        self.FRAME_WIDTH  = 550
        self.FRAME_HEIGHT = 600
        self.FRAME_RATE   = 60

        self.BG_DAY_IMG = pygame.transform.scale(
            pygame.image.load("./assets/background-day.png"),
            (self.FRAME_WIDTH, self.FRAME_HEIGHT)
        )

        self.BASE_HEIGHT = 30
        self.BASE_IMG = pygame.transform.scale(
            pygame.image.load("./assets/base.png"),
            (self.FRAME_WIDTH, self.BASE_HEIGHT)
        )


        self.MAX_TUBE_H = int(self.FRAME_HEIGHT * 0.6)
        self.MIN_TUBE_H = int(self.FRAME_HEIGHT * 0.4)
        self.TUBE_W = 50

        self.TUBE_IMG = pygame.transform.scale(
            pygame.image.load("./assets/tube.png"),
            (self.TUBE_W, self.MAX_TUBE_H)
        )

        self.TUBE_VEL = 3
        self.TUBE_HEIGHTS = [
            _ for _ in range(
                self.MIN_TUBE_H,
                self.MAX_TUBE_H,
                5
            )
        ]
        self.TUBE_GAP = 120
        self.TUBE_SPACE = 300

        self.BIRD_W = 50
        self.BIRD_H = 40
        self.BIRD_POS = np.array(
            [50, self.FRAME_HEIGHT//2 - self.BIRD_H],
            dtype=np.float64
        )
        self.BIRD_VEL = np.array([0, -4], dtype=np.float64)
        self.BOUNCE_VEL = np.array([0, -4], dtype=np.float64)

        self.FLAP_VEL = -4.5
        self.GRAVITY = 0.2
        self.PAUSING = False

        self.GAME_OVER = False
        self.GAME_OVER_TXT_Y = 0
        self.GAME_OVER_TXT_VEL = 0
        self.GAME_OVER_TXT_W = 400
        self.GAME_OVER_TXT_H = 100
        self.GAME_OVER_IMG = pygame.transform.scale(
            pygame.image.load("./assets/gameover.png"),
            (
                self.GAME_OVER_TXT_W,
                self.GAME_OVER_TXT_H
            )
        )

        self.NUM_W = 20
        self.NUM_H = 30
        self.NUM_IMGES = [
            pygame.transform.scale(
                pygame.image.load(
                    f"./assets/numbers/{digit}.png"
                ), (self.NUM_W, self.NUM_H)
            )
            for digit in range(10)
        ]
        
        self.SCORE = 0
        self.SCORE_Y = 30
        self.SCORE_X = 30


def show_score(screen, score: int):
    x = CFG.SCORE_X

    for digit_char in str(score):
        digit = int(digit_char)
        screen.blit(
            CFG.NUM_IMGES[digit],
            (x, CFG.SCORE_Y)
        )
        x += CFG.NUM_W + 2


class Colors:
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    WHITE = (255, 255, 255)

CFG = Configurations()
COL = Colors()


BIRDS = {
    "blue": {
        "up"  : "./assets/bluebird-upflap.png",
        "mid" : "./assets/bluebird-midflap.png",
        "down": "./assets/bluebird-downflap.png"
    },
    "red": {
        "up"  : "./assets/redbird-upflap.png",
        "mid" : "./assets/redbird-midflap.png",
        "down": "./assets/redbird-downflap.png"
    },
    "yellow": {
        "up"  : "./assets/yellowbird-upflap.png",
        "mid" : "./assets/yellowbird-midflap.png",
        "down": "./assets/yellowbird-downflap.png"
    }
}


class Bird:
    def __init__(self):
        self.pos = CFG.BIRD_POS.copy()
        self.vel = CFG.BIRD_VEL.copy()
        self.bounce_vel = CFG.BOUNCE_VEL.copy()
        
        self.selected = random.choice(list(BIRDS))
        self.bird_img = BIRDS[self.selected]["mid"]

    def get_pos(self):
        if self.pos[1] < CFG.FRAME_HEIGHT - CFG.BASE_HEIGHT:
            self.vel[1] += CFG.GRAVITY
            self.pos += self.vel

        # TOUCH FRAME TOP
        if self.pos[1] <= 0:
            self.pos[1] = 0
            self.vel[1] = 0
            CFG.PAUSING = True

        # TOUCH FRAME BOTTOM
        elif self.pos[1] + CFG.BIRD_H >= CFG.FRAME_HEIGHT - CFG.BASE_HEIGHT:
            self.pos[1] = CFG.FRAME_HEIGHT - CFG.BIRD_H - CFG.BASE_HEIGHT
            CFG.PAUSING = True
            CFG.GAME_OVER = True
            

    def render_bird_img(self, img_path: str):
        return pygame.transform.scale(
            pygame.image.load(img_path),
            (CFG.BIRD_W, CFG.BIRD_H)
        )
    
    def render(self, screen):
        self.get_pos()

        if self.vel[1] > 0:
            self.bird_img = BIRDS[self.selected]["up"]
        elif self.vel[1] == 0:
            self.bird_img = BIRDS[self.selected]["mid"]
        else:
            self.bird_img = BIRDS[self.selected]["down"]

        self.surface = self.render_bird_img(self.bird_img)
        self.mask = pygame.mask.from_surface(self.surface)
        self.img = screen.blit(
            self.surface,
            (self.pos[0], self.pos[1])
        )


def flip_img(
        img,
        flip_x: bool=False,
        flip_y: bool=False
    ):
    return pygame.transform.flip(img, flip_x, flip_y)


def draw_tube(screen, tube_x, tube_h):
    top_tube_img = flip_img(CFG.TUBE_IMG, flip_y=True)
    top_tube_y = tube_h - CFG.MAX_TUBE_H
    tube_rect = pygame.Rect(
        tube_x,
        top_tube_y,
        CFG.TUBE_W,
        CFG.MAX_TUBE_H
    )
    screen.blit(
        top_tube_img,
        (tube_x, top_tube_y)
    )
    tube_mask = pygame.mask.from_surface(
        top_tube_img
    )

    lower_tube_y = tube_h + CFG.TUBE_GAP
    tube_inv_rect = pygame.Rect(
        tube_x,
        lower_tube_y,
        CFG.TUBE_W,
        CFG.MAX_TUBE_H
    )
    screen.blit(
        CFG.TUBE_IMG,
        (tube_x, lower_tube_y)
    )
    tube_inv_mask = pygame.mask.from_surface(CFG.TUBE_IMG)
    
    return (
        [tube_rect, tube_mask],
        [tube_inv_rect, tube_inv_mask]
    )


def masks_collide(mask_1, rect_1, mask_2, rect_2):
    offset = (rect_2.x - rect_1.x, rect_2.y - rect_1.y)
    return mask_1.overlap(mask_2, offset)


def game_over(screen):
    target_y = int(CFG.FRAME_HEIGHT/2) - int(CFG.GAME_OVER_TXT_H/2)
    if CFG.GAME_OVER_TXT_Y < target_y:
        CFG.GAME_OVER_TXT_VEL += CFG.GRAVITY
        CFG.GAME_OVER_TXT_Y += CFG.GAME_OVER_TXT_VEL

    else:
        CFG.GAME_OVER_TXT_VEL = 0
        CFG.GAME_OVER_TXT_Y = target_y

    screen.blit(
        CFG.GAME_OVER_IMG,
        (
            int(CFG.FRAME_WIDTH/2) - int(CFG.GAME_OVER_TXT_W/2),
            CFG.GAME_OVER_TXT_Y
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
        for tube_rect, tube_mask in [tube1, tube1_inv, tube2, tube2_inv]:
            if masks_collide(
                bird.mask,
                bird.img,
                tube_mask,
                tube_rect
            ):
                bird.vel = bird.bounce_vel
                CFG.PAUSING = True

        if CFG.PAUSING:
            CFG.TUBE_VEL = 0
            game_over(screen)

        # Update Score
        if (
            bird.pos[0] > tube1_x + CFG.TUBE_W and
            not tube1_pass
        ):
            CFG.SCORE += 1
            tube1_pass = True
        
        if (
            bird.pos[0] > tube2_x + CFG.TUBE_W and
            not tube2_pass
        ):
            CFG.SCORE += 1
            tube2_pass = True

        show_score(screen, CFG.SCORE)

        screen.blit(
            CFG.BASE_IMG,
            (0, CFG.FRAME_HEIGHT - CFG.BASE_HEIGHT)
        )

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            mouse_event = (
                event.type == pygame.MOUSEBUTTONDOWN and
                event.button == 1
            )

            key_event = (
                event.type == pygame.KEYDOWN and
                (
                    event.key == pygame.K_UP or
                    event.key == pygame.K_SPACE
                )
            )

            if (
                (key_event or mouse_event) and
                not CFG.PAUSING
            ):
                bird.vel = np.array(
                    [0, CFG.FLAP_VEL],
                    dtype=np.float64
                )

            # PLAY AGAIN
            if (
                (key_event or mouse_event) and
                CFG.GAME_OVER
            ):
                bird.__init__()

                CFG.PAUSING = False
                CFG.GAME_OVER = False

                CFG.TUBE_VEL = 3
                CFG.GAME_OVER_TXT_Y = 0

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