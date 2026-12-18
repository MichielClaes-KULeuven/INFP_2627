import arcade

from tellermodel import TellerModel
from cirkelview import CirkelView
from dotsview import DotsView

class SuperView:
    model: TellerModel
    sprites: arcade.SpriteList


    def __init__(self, model: TellerModel):
        self.model = model
        self.sprites = arcade.SpriteList()

        self.cirkelview = CirkelView(model, 400, 400)
        self.cirkelview.center_x = 200
        self.cirkelview.center_y = 200
        self.sprites.append(self.cirkelview)

        self.dotsview = DotsView(model, 400, 400)
        self.dotsview.center_x = 200
        self.dotsview.center_y = 200
        self.sprites.append(self.dotsview)

    def refresh(self):
        self.cirkelview.refresh()
        self.dotsview.refresh()

    def draw(self):
        self.sprites.draw()