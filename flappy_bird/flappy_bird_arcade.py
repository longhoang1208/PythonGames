import arcade
import os
import random
import numpy as np


os.chdir(os.path.dirname(os.path.abspath(__file__)))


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


class Configurations:
    def __init__(self):
        self.FRAME_WIDTH  = 550
        self.FRAME_HEIGHT = 600
        self.FRAME_RATE   = 60

        self.BG_DAY_IMG = arcade.load_texture("./assets/background-day.png")

        self.BASE = arcade.Sprite(arcade.load_texture("./assets/base.png"))
        self.BASE.width = self.FRAME_WIDTH
        self.BASE.height = 30
        self.BASE.center_x = self.BASE.width // 2
        self.BASE.center_y = self.BASE.height // 2

        self.MAX_TUBE_H = int(self.FRAME_HEIGHT * 0.6)
        self.MIN_TUBE_H = int(self.FRAME_HEIGHT * 0.4)
        
        self.TUBE_W = 50
        self.TUBE_IMG_H = 400

        self.TUBE_IMG_PATH = "./assets/tube.png"

        self.TUBE_VEL = 3
        self.TUBE_HEIGHTS = [
            _ for _ in range(
                self.MIN_TUBE_H,
                self.MAX_TUBE_H,
                5
            )
        ]
        self.TUBE_GAP = 60
        self.TUBE_SPACE = 300

        self.BIRD_W = 50
        self.BIRD_H = 40

        self.BIRD_POS = [80, self.FRAME_HEIGHT//2 + self.BIRD_H]

        self.FLAP_VEL = 5
        self.BOUNCE_VEL = 3
        self.GRAVITY = 0.2
        self.PAUSING = False

        self.GAME_OVER = False
        self.GAME_OVER_TXT_Y = 0
        self.GAME_OVER_TXT_VEL = 0
        self.GAME_OVER_TXT_W = 400
        self.GAME_OVER_TXT_H = 100
        self.GAME_OVER_IMG = arcade.load_texture("./assets/gameover.png")

        self.NUM_W = 20
        self.NUM_H = 30
        self.NUM_IMGES = [
            arcade.load_texture(f"./assets/numbers/{digit}.png")
            for digit in range(10)
        ]
        
        self.SCORE = 0
        self.SCORE_Y = self.FRAME_HEIGHT - self.NUM_H - 20
        self.SCORE_X = 30


class Colors:
    BLUE = (0, 0, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    WHITE = (255, 255, 255)

CFG = Configurations()
COL = Colors()


class Tube(arcade.Sprite):
    def __init__(self, center_x: int, height: int, is_inverse: bool=False):
        super().__init__()

        self.texture = arcade.load_texture(CFG.TUBE_IMG_PATH)

        if not is_inverse: 
            self.texture = self.texture.flip_vertically()
        
        self.center_x = center_x
        self.get_center_y(height, is_inverse)
        self.width = CFG.TUBE_W
        
        self.is_passed = False

    def get_center_y(self, height: int, is_inverse: bool=False):
        if is_inverse:
            top_margin = height + CFG.TUBE_GAP
            self.center_y = CFG.FRAME_HEIGHT - CFG.TUBE_IMG_H//2 - top_margin
            return
        
        self.center_y = CFG.FRAME_HEIGHT + CFG.TUBE_IMG_H//2 - height

    def update(self, delta_time):
        if CFG.PAUSING: return

        self.center_x -= CFG.TUBE_VEL


class Bird(arcade.Sprite):
    def __init__(self):
        super().__init__()

        self.BIRD_IMGS = {}
        for bird_colors, bird_imgs in BIRDS.items():
            bird_sprites = {}

            for flap_stat, img in bird_imgs.items():
                bird_sprites[flap_stat] = arcade.load_texture(img)
                bird_sprites[flap_stat]
                
            self.BIRD_IMGS[bird_colors] = bird_sprites
        
        self.center_x, self.center_y = CFG.BIRD_POS.copy()
        self.init_vel = 4
        self.vel = self.init_vel
        
        self.selected = random.choice(list(self.BIRD_IMGS))
        self.bird_img = self.BIRD_IMGS[self.selected]["mid"]
        
        self.texture = self.bird_img
        self.width = CFG.BIRD_W
        self.height = CFG.BIRD_H

    def get_pos(self):        
        self.vel -= CFG.GRAVITY
        self.center_y += self.vel
        bird_bottom = self.center_y - CFG.BIRD_H//2

        # TOUCH FRAME TOP
        if bird_bottom + self.height >= CFG.FRAME_HEIGHT:
            self.center_y = CFG.FRAME_HEIGHT - self.height//2
            self.vel = 0
            CFG.PAUSING = True

        # TOUCH FRAME BOTTOM
        if arcade.check_for_collision(self, CFG.BASE):
            self.center_y = CFG.BASE.height + self.height//2
            
            if not CFG.GAME_OVER:
                self.vel = CFG.BOUNCE_VEL
            else:
                self.vel = 0
            
            CFG.PAUSING = True
            CFG.GAME_OVER = True

    def update_angle(self):
        d = self.vel * 0.25
        if d > 0:
            self.angle = max(-20, -d * 20)
        elif d < 0:
            self.angle = min(20, -d * 20)
        else:
            self.angle = 0

    def render(self):
        self.get_pos()
        self.update_angle()

        if self.vel < 0:
            self.bird_img = self.BIRD_IMGS[self.selected]["up"]
        elif self.vel == 0:
            self.bird_img = self.BIRD_IMGS[self.selected]["mid"]
        else:
            self.bird_img = self.BIRD_IMGS[self.selected]["down"]

        self.texture = self.bird_img

    def reset(self):
        self.center_x, self.center_y = CFG.BIRD_POS.copy()
        self.init_vel = 4
        self.vel = self.init_vel
        
        self.selected = random.choice(list(self.BIRD_IMGS))
        self.bird_img = self.BIRD_IMGS[self.selected]["mid"]
        
        self.texture = self.bird_img


def game_over():
    target_y = int(CFG.FRAME_HEIGHT/2) - int(CFG.GAME_OVER_TXT_H/2)
    if CFG.GAME_OVER_TXT_Y < target_y:
        CFG.GAME_OVER_TXT_VEL += CFG.GRAVITY
        CFG.GAME_OVER_TXT_Y += CFG.GAME_OVER_TXT_VEL

    else:
        CFG.GAME_OVER_TXT_VEL = 0
        CFG.GAME_OVER_TXT_Y = target_y
        CFG.GAME_OVER = True


class GameView(arcade.View):
    def __init__(self):
        super().__init__()

        self.bird = Bird()
        self.bird_sprites = arcade.SpriteList()
        self.bird_sprites.append(self.bird)

        tube1_x = CFG.FRAME_WIDTH + CFG.TUBE_W
        tube2_x = tube1_x + CFG.TUBE_SPACE
        
        tube_1_h = random.choice(CFG.TUBE_HEIGHTS)
        tube_2_h = random.choice(CFG.TUBE_HEIGHTS)

        self.tubes = []

        self.tube_1 = Tube(tube1_x, tube_1_h)
        self.tube_1_inv = Tube(tube1_x, tube_1_h, True)
        self.tube_2 = Tube(tube2_x, tube_2_h)
        self.tube_2_inv = Tube(tube2_x, tube_2_h, True)

        self.tubes.append(self.tube_1)
        self.tubes.append(self.tube_1_inv)
        self.tubes.append(self.tube_2)
        self.tubes.append(self.tube_2_inv)

        self.sprites = arcade.SpriteList()
        for tube in self.tubes:
            self.sprites.append(tube)
        
        self.sprites.append(CFG.BASE)

    def show_score(self):
        x = CFG.SCORE_X

        for char in str(CFG.SCORE):
            digit = int(char)
            digit_tex = CFG.NUM_IMGES[digit]
            arcade.draw_texture_rect(
                digit_tex,
                arcade.LBWH(
                    x,
                    CFG.SCORE_Y,
                    CFG.NUM_W,
                    CFG.NUM_H
                )
            )
            x += CFG.NUM_W + 2

    def on_update(self, delta_time):
        if self.tube_1.center_x + self.tube_1.width <= 0:
            height = random.choice(CFG.TUBE_HEIGHTS)
            self.tube_1.center_x = CFG.FRAME_WIDTH + self.tube_1.width
            self.tube_1.get_center_y(height)
            self.tube_1.is_passed = False

            self.tube_1_inv.center_x = CFG.FRAME_WIDTH + self.tube_1.width
            self.tube_1_inv.get_center_y(height, True)
            self.tube_1_inv.is_passed = False
        
        if self.tube_2.center_x + self.tube_2.width <= 0:
            height = random.choice(CFG.TUBE_HEIGHTS)
            self.tube_2.center_x = CFG.FRAME_WIDTH + self.tube_2.width
            self.tube_2.get_center_y(height)
            self.tube_2.is_passed = False

            self.tube_2_inv.center_x = CFG.FRAME_WIDTH + self.tube_2.width
            self.tube_2_inv.get_center_y(height, True)
            self.tube_2_inv.is_passed = False

        for tube in self.tubes:
            tube.update(delta_time)

        self.bird.render()

        if (not self.tube_1.is_passed and
            self.tube_1.center_x + self.tube_1.width <
            self.bird.center_x - self.bird.width
        ):
            CFG.SCORE += 1
            self.tube_1.is_passed = True
            self.tube_1_inv.is_passed = True

        if (not self.tube_2.is_passed and
            self.tube_2.center_x + self.tube_2.width <
            self.bird.center_x - self.bird.width
        ):
            CFG.SCORE += 1
            self.tube_2.is_passed = True
            self.tube_2_inv.is_passed = True

        for tube in self.tubes:
            if arcade.check_for_collision(self.bird, tube):
                if not CFG.PAUSING:
                    self.bird.vel = CFG.BOUNCE_VEL
                CFG.PAUSING = True

    def reset_game(self):
        self.bird.reset()

        self.tube_1.center_x = CFG.FRAME_WIDTH + CFG.TUBE_W
        self.tube_1_inv.center_x = CFG.FRAME_WIDTH + CFG.TUBE_W
        
        self.tube_2.center_x = self.tube_1.center_x + CFG.TUBE_SPACE
        self.tube_2_inv.center_x = self.tube_1_inv.center_x + CFG.TUBE_SPACE

    def on_mouse_press(self, x, y, button, modifiers):
        if CFG.GAME_OVER:
            CFG.PAUSING = False
            CFG.GAME_OVER = False
            self.reset_game()

        if not CFG.PAUSING:
            self.bird.vel = CFG.FLAP_VEL

    def on_key_press(self, symbol, modifiers):
        event = symbol == arcade.key.UP or symbol == arcade.key.SPACE

        if CFG.GAME_OVER and event:
            CFG.PAUSING = False
            CFG.GAME_OVER = False
            self.reset_game()

        if not CFG.PAUSING and event:
            self.bird.vel = CFG.FLAP_VEL

    def on_draw(self):
        self.clear()

        arcade.draw_texture_rect(
            CFG.BG_DAY_IMG,
            arcade.LRBT(0, CFG.FRAME_WIDTH, 0, CFG.FRAME_HEIGHT)
        )

        self.sprites.draw()        
        self.bird_sprites.draw()
        self.show_score()


def main():
    window = arcade.Window(CFG.FRAME_WIDTH, CFG.FRAME_HEIGHT, "Flappy Bird")
    game = GameView()
    window.show_view(game)
    arcade.run()


if __name__=="__main__":
    main()