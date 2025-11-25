import math
import time
import arcade
from settings import *
from bullet import Bullet


class Red_tank(arcade.Sprite):
    def __init__(self, window):
        super().__init__("red.png", 0.1)
        self.window = window

        self.active = True
        self.shots = 0

        self.angle = 180

        self.time = time.time()

        self.part_x = 0
        self.part_y = 0

    def fire(self):
        if time.time() - self.time >= 2:
            self.part_x = math.cos(math.radians(self.angle))
            self.part_y = math.sin(math.radians(self.angle))
            bullet = Bullet("red_bullet.png", self)
            self.window.red_bullets.append(bullet)
            self.time = time.time()

    def update(self):
        if self.active:
            radius = arcade.get_distance_between_sprites(self, self.window.tank)
            hits = arcade.check_for_collision_with_list(self, self.window.green_bullets)

            for hit in hits:
                self.shots += 1
                hit.kill()

            if self.shots >= 5:
                self.texture = arcade.load_texture("red_broken.png")
                self.shots = 5
                self.active = False

            delta_x = self.window.tank.center_x - self.center_x
            delta_y = self.window.tank.center_y - self.center_y

            if radius <= 250:
                self.angle = math.degrees(math.atan2(delta_y, delta_x))

                self.fire()
            elif arcade.get_distance_between_sprites(self, self.window.green_base) <= 400:
                delta_x = self.window.green_base.center_x - self.center_x
                delta_y = self.window.green_base.center_y - self.center_y
                self.angle = math.degrees(math.atan2(delta_y, delta_x))

                self.part_x = math.cos(math.radians(self.angle))
                self.part_y = math.sin(math.radians(self.angle))
                self.fire()
            else:
                self.angle = 180
                self.center_x -= 1

    def draw(self):
        super().draw()

        arcade.draw_rectangle_outline(self.center_x, self.center_y + 50, 50, 15, (255, 0, 0), 1)
        indent = self.shots * 10
        arcade.draw_rectangle_filled(self.center_x - indent / 2, self.center_y + 50, 50 - indent, 15, ORANGE)
