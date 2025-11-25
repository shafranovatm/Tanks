import arcade
import math
from settings import *


class Tank(arcade.Sprite):
    def __init__(self, window):
        super().__init__("green.png", 0.1)
        self.window = window

        self.active = True
        self.shots = 0

    def update(self):
        if self.active:
            self.angle += self.change_angle
            self.part_x = math.cos(math.radians(self.angle))
            self.part_y = math.sin(math.radians(self.angle))
            self.center_y += self.part_y * self.change_y
            self.center_x += self.part_x * self.change_x

            if self.right > SCREEN_WIDTH:
                self.right = SCREEN_WIDTH
            if self.left <= 0:
                self.left = 0

            if self.top > SCREEN_HEIGHT:
                self.top = SCREEN_HEIGHT
            if self.bottom <= 0:
                self.bottom = 0

            hits = arcade.check_for_collision_with_list(self, self.window.red_bullets)

            for hit in hits:
                self.shots += 1
                hit.kill()

            if self.shots >= 5:
                self.texture = arcade.load_texture("green_broken.png")
                self.shots = 5
                self.active=False

    def draw(self):
        super().draw()

        indent = self.shots * 10
        if indent > 50:
            indent = 50
        else:
            indent = self.shots * 10


        arcade.draw_rectangle_outline(self.center_x, self.center_y + 50, 50, 15, (255, 0, 0), 1)
        arcade.draw_rectangle_filled(self.center_x - indent / 2, self.center_y + 50, 50 - indent, 15, GREEN)
