import arcade
from settings import *


class Base(arcade.Sprite):
    def __init__(self, picture, window, color_hp):
        super().__init__(picture, 1.7)
        self.window = window
        self.color_hp = color_hp

        self.shots = 0


    def update(self):
        hits_red = arcade.check_for_collision_with_list(self,self.window.red_bullets)
        hits_green = arcade.check_for_collision_with_list(self, self.window.green_bullets)

        for hit in hits_red:
            self.shots += 1
            hit.kill()

        for hit in hits_green:
            self.shots += 1
            hit.kill()

    def draw(self):
        super().draw()

        indent = self.shots * 10
        if indent > 250:
            indent = 250
        else:
            indent = self.shots * 10

        arcade.draw_rectangle_outline(self.center_x, self.center_y+320, 250, 15, (255, 0, 0), 3)
        arcade.draw_rectangle_filled(self.center_x - indent/2, self.center_y+320, 250 - indent, 15, self.color_hp)


