import arcade
import traceback
from typing import TYPE_CHECKING
from PIL import Image, ImageDraw

if TYPE_CHECKING:
    # PyCharm leest dit WEL voor autocompletion, maar Python voert dit NOOIT uit bij runtime!
    BasePillow = ImageDraw.ImageDraw
else:
    # Wat Python écht gebruikt tijdens de uitvoering:
    BasePillow = object

class MyPillow(BasePillow):
    def __init__(self, draw_object):
        # Gebruik _canvas_draw om naambotsing met Arcade's .draw() te voorkomen
        self._canvas_draw = draw_object

    def __getattr__(self, name):
        # Stuurt alle tekencommando's (.ellipse, .rectangle, etc.) direct door naar Pillow
        return getattr(self._canvas_draw, name)


class WrapperWindow(arcade.Window):
    def __init__(self, breedte, hoogte, titel, student_generator_functie, *args, **kwargs):
        super().__init__(breedte, hoogte, titel, resizable=False)
        arcade.set_background_color(arcade.color.WHITE)

        # 1. Pillow Image & Canvas aanmaken
        self.image = Image.new("RGBA", (breedte, hoogte), (255, 255, 255, 255))
        self.draw_context = ImageDraw.Draw(self.image)
        self.my_pillow = MyPillow(self.draw_context)

        # 2. Maak een Texture & Sprite aan voor weergave
        self.texture = arcade.Texture(self.image)
        self.sprite = arcade.Sprite(self.texture)
        self.sprite.center_x = breedte / 2
        self.sprite.center_y = hoogte / 2

        self.sprite_list = arcade.SpriteList()
        self.sprite_list.append(self.sprite)

        # 3. Koppel de studentenfunctie (generator) met eventuele extra argumenten (*args, **kwargs)
        self.generator = student_generator_functie(self.my_pillow, *args, **kwargs)
        self.wachttijd = 0.0

        arcade.schedule(self.update_stappen, 1 / 60)

    def update_stappen(self, delta_time: float):
        if self.wachttijd > 0:
            self.wachttijd -= delta_time
            return

        try:
            # Haal het getal na `yield` op
            if (self.generator is not None):
                pauze_tijd = next(self.generator)
            else:
                pauze_tijd = 0

            # Ververs de GUI op de hoofdthread
            self.texture = arcade.Texture(self.image)
            self.sprite.texture = self.texture

            if isinstance(pauze_tijd, (int, float)):
                self.wachttijd = pauze_tijd

        except StopIteration:
            # Laatste frame nog 1 keer verversen als de code klaar is
            self.texture = arcade.Texture(self.image)
            self.sprite.texture = self.texture
            arcade.unschedule(self.update_stappen)
        except Exception:
            print("\n[FOUT IN STUDENTENCODE]:")
            traceback.print_exc()
            arcade.unschedule(self.update_stappen)

    def on_draw(self):
        self.clear()
        self.sprite_list.draw()


def start_my_arcade(student_code_functie, *args, breedte=600, hoogte=600, titel="Pillow Demo", **kwargs):
    WrapperWindow(breedte, hoogte, titel, student_code_functie, *args, **kwargs)
    arcade.run()