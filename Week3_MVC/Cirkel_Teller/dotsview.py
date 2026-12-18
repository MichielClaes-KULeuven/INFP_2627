import random

import arcade
from tellermodel import TellerModel
from PIL import Image, ImageDraw, ImageFont

class DotsView(arcade.Sprite):
    model: TellerModel
    sprite_height: int
    sprite_width: int
    dot_radius: int

    def __init__(self, model: TellerModel, width: int = 100, height: int = 100):
        super().__init__(width=width, height=height)
        self.model = model
        self.sprite_height = height
        self.sprite_width = width
        self.dot_radius = 4
        self.refresh()


    def refresh(self):
        image = Image.new("RGBA", (self.sprite_width, self.sprite_height)
                          ,(255,255,255,0))
        draw = ImageDraw.Draw(image)

        for i in range(self.model.aantal_clicks):
            x = random.randrange(self.dot_radius, self.sprite_width - self.dot_radius)
            y = random.randrange(self.dot_radius, self.sprite_height - self.dot_radius)
            draw.circle((x,y), radius=self.dot_radius, fill="red")

        self.texture = arcade.Texture(image)