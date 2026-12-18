from models import CirkelSpel
from views import CirkelSpelView
from controllers import CirkelSpelController
import arcade

if __name__ == "__main__":
    model = CirkelSpel(10)
    view = CirkelSpelView(model)
    controller = CirkelSpelController(model, view)
    arcade.run()