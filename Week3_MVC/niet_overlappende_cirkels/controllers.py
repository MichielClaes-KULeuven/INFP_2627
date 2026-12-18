import arcade
from models import CirkelSpel
from views import CirkelSpelView, CirkelView, ScoreView

class CirkelSpelController(arcade.Window):
    my_model: CirkelSpel
    my_view: CirkelSpelView

    def __init__(self, model: CirkelSpel, view: CirkelSpelView):
        super().__init__(width=CirkelView.SCHERM_GROOTTE,
                         height=CirkelView.SCHERM_GROOTTE+ScoreView.HOOGTE,
                         title="CirkelSpel", pixel_perfect=True)
        self.my_model = model
        self.my_view = view

        self.background_color = arcade.color.WHITE

    def on_draw(self):
        self.clear()
        self.my_view.draw()

    # TODO 5
    # Maak een on_mouse_press om het volgende getal te plaatsen
    def on_mouse_press(self, x:int , y:int, button: int, modifiers: int):
        if button == arcade.MOUSE_BUTTON_LEFT:
            geklikte_cirkel = self.my_view.get_cirkel_op(x, y)
            if geklikte_cirkel is not None:
                self.my_model.plaats_getal_in_cirkel(geklikte_cirkel)
                self.my_view.refresh()

    # TODO 6
    # Maak een on_key_press met R om te resetten en spatie om cirkel toe te voegen
    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.R:
            aantal = self.my_model.get_aantal_cirkels()
            self.my_model.reset(aantal)
            self.my_view.refresh()
        elif symbol == arcade.key.SPACE:
            self.my_model.add_cirkel()
            self.my_view.refresh()
        elif symbol == arcade.key.ESCAPE:
            arcade.close_window()
