import arcade
from tellermodel import TellerModel
from PIL import Image, ImageDraw, ImageFont


class CirkelView(arcade.Sprite):
    model: TellerModel
    sprite_width: int
    sprite_height: int

    def __init__(self, model: TellerModel, width: int = 400, height: int = 450) :
        super().__init__(width= width, height= height)
        self.model = model
        self.sprite_width = width
        self.sprite_height = height
        self.font = ImageFont.truetype("arial.ttf", 18)
        self.refresh()




    def refresh(self):
        image = Image.new("RGBA" ,
                          (self.sprite_width, self.sprite_height),
                          (255, 255, 255, 0))
        draw = ImageDraw.Draw(image)

        cx = self.sprite_width / 2
        cy = self.sprite_height / 2
        r = 2 * self.model.aantal_clicks
        draw.circle((cx,cy), radius=r, fill="blue")
        draw.text((cx,cy), str(self.model.aantal_clicks), font=self.font, anchor="mm")
        self.texture = arcade.Texture(image)

