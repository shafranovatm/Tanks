import arcade
import math
import time
from settings import *
from tank import Tank
from red_tank import Red_tank
from bullet import Bullet
from base import Base


class Game(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        # upload textures
        self.bg = arcade.load_texture("background.png")

        # self.shot_sound = arcade.load_sound("shot.mp3")

        self.tank = Tank(self)
        self.green_base = Base("green_base.png", self, GREEN)
        self.red_base = Base("red_base.png", self, ORANGE)

        self.red_bullets = arcade.SpriteList()
        self.green_bullets = arcade.SpriteList()
        self.red_tanks = arcade.SpriteList()

        self.left_pressed = False
        self.right_pressed = False
        self.up_pressed = False
        self.down_pressed = False

        self.timer_count = time.time()

        self.run = True

        self.win = ""

        self.setup()

    def setup(self):
        self.tank.center_x = SCREEN_WIDTH / 3
        self.tank.center_y = SCREEN_HEIGHT / 2

        self.green_base.center_y = SCREEN_HEIGHT / 2
        self.green_base.center_x = 165

        self.red_base.center_y = SCREEN_HEIGHT / 2
        self.red_base.center_x = 1035

        for i in range(1, 4):
            red_tank = Red_tank(self)
            red_tank.center_x = 800
            red_tank.center_y = 200 * i - 50
            self.red_tanks.append(red_tank)

    def update(self, delta_time):
        if self.run:
            red_destroyed = 0
            self.tank.update()
            self.red_bullets.update()
            self.green_bullets.update()
            self.red_base.update()
            self.green_base.update()
            for tank in self.red_tanks:
                tank.update()

            if self.green_base.shots >= 25 or self.tank.shots >= 5:
                self.run = False
                self.win = "red"

            for tank in self.red_tanks:
                if tank.shots >= 5:
                    red_destroyed += 1

            if self.red_base.shots >= 25 and red_destroyed == 3:
                self.run = False
                self.win = "green"

            self.timer = round(time.time() - self.timer_count)

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.bg)
        self.tank.draw()
        self.green_base.draw()
        self.red_base.draw()

        self.red_bullets.draw()
        self.green_bullets.draw()

        for tank in self.red_tanks:
            tank.draw()

        arcade.draw_text(f"Timer:{self.timer}", 30, 600, arcade.color.WHEAT, 20)

        if not self.run:
            if self.win == "red":
                arcade.draw_text("You lost!", SCREEN_WIDTH / 2 - 75, SCREEN_HEIGHT / 2, (255, 255, 255), 50)
            elif self.win == "green":
                arcade.draw_text("You win!", SCREEN_WIDTH / 2 - 75, SCREEN_HEIGHT / 2, (255, 255, 255), 50)

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.RIGHT:
            self.tank.change_angle = 2.5
            self.right_pressed = True
            self.left_pressed = False
        if symbol == arcade.key.LEFT:
            self.tank.change_angle = -2.5
            self.left_pressed = True
            self.right_pressed = False

        if symbol == arcade.key.UP:
            self.tank.change_x = 4
            self.tank.change_y = 4
            self.up_pressed = True
            self.down_pressed = False
        if symbol == arcade.key.DOWN:
            self.tank.change_x = -3
            self.tank.change_y = -3
            self.up_pressed = False
            self.down_pressed = True

        if symbol == arcade.key.SPACE and self.tank.active:
            bullet = Bullet("green_bullet.png", self.tank)
            self.green_bullets.append(bullet)

            # arcade.play_sound(self.shot_sound)

    def on_key_release(self, symbol: int, modifiers: int):
        if symbol == arcade.key.RIGHT and not self.left_pressed:
            self.tank.change_angle = 0
        if symbol == arcade.key.LEFT and not self.right_pressed:
            self.tank.change_angle = 0

        if symbol == arcade.key.UP and not self.down_pressed:
            self.tank.change_x = 0
            self.tank.change_y = 0
        if symbol == arcade.key.DOWN and not self.up_pressed:
            self.tank.change_x = 0
            self.tank.change_y = 0


window = Game(SCREEN_WIDTH, SCREEN_HEIGHT, TITLE)
arcade.run()
