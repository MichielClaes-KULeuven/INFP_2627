import arcade
from PIL import Image, ImageDraw, ImageFont
from models import Cirkel, CirkelSpel

class CirkelView(arcade.Sprite):
    model: Cirkel
    schaal: int = 5
    SCHERM_GROOTTE: int = 500

    def __init__(self, model: Cirkel):
        super().__init__()

        self.model = model
        self.center_x = model.center_x * self.schaal
        # Omzetting van Pillow-assenstelsel (y=0 bovenaan) naar Arcade (y=0 onderaan)
        self.center_y = self.SCHERM_GROOTTE - (model.center_y * self.schaal)

        self.refresh()

    def refresh(self):
        # image zo klein mogelijk maken zodat we straks op de sprite kunnen klikken
        scherm_straal = max(self.schaal, self.model.straal * self.schaal)

        image = Image.new("RGBA", (scherm_straal*2+3, scherm_straal*2+3), (255, 255, 255, 0))
        draw = ImageDraw.Draw(image)

        # TODO 2
        # teken een kleine grijze cirkel met als straal de schaal, als de straal 0 is
        # teken anders een cirkel met als schermstraal de logische straal * de schaal
        # de kleur moet zwart zijn als de cirkel nog niet overlappend is, en anders rood
        # teken ook de straal als tekst op het middelpunt (in het wit)
        if self.model.straal == 0:
            draw.circle((scherm_straal, scherm_straal),
                        radius=scherm_straal, fill=arcade.color.LIGHT_GRAY)
        else:
            cirkel_straal = self.model.straal * self.schaal
            if self.model.overlappend:
                kleur = "red"
            else:
                kleur = "black"
            draw.circle((scherm_straal, scherm_straal),
                        radius=cirkel_straal, fill=kleur)

        font = ImageFont.truetype("arial.ttf", 16)
        draw.text((scherm_straal, scherm_straal), text= str(self.model.straal),
                  fill="white", font=font, anchor="mm")
        self.texture = arcade.Texture(image)

class ScoreView(arcade.Sprite):
    model: CirkelSpel
    HOOGTE: int = 40

    def __init__(self, model: CirkelSpel):
        super().__init__()
        self.model = model
        self.center_x = CirkelView.SCHERM_GROOTTE / 2
        self.center_y = self.HOOGTE / 2

        self.refresh()

    def refresh(self):
        breedte = CirkelView.SCHERM_GROOTTE
        image = Image.new("RGBA", (breedte, self.HOOGTE), (235, 235, 235, 255))
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype("arial.ttf", 16)

        # TODO 3
        # Teken score, highscore en het volgende getal in het zwart

        cy = self.HOOGTE /2
        draw.text((15,cy), text= "Score: " + str(self.model.get_totaal_score()),
                  fill="black", font=font, anchor="lm")

        draw.text((175,cy), text= "Highscore: " + str(self.model.highscore),
                  fill="black", font=font, anchor="lm")

        draw.text((340,cy), text= "Volgend: " + str(self.model.te_plaatsen_getal),
                  fill="blue", font=font, anchor="lm")

        self.texture = arcade.Texture(image)

class CirkelSpelView:
    model: CirkelSpel
    cirkel_sprites: arcade.SpriteList
    score_view: ScoreView

    def __init__(self, model: CirkelSpel):
        self.model = model
        self.cirkel_sprites = arcade.SpriteList()
        self.score_view = ScoreView(model)
        self.refresh()

    def refresh(self):
        # TODO 1a
        # wis alle cirkel_sprites en voeg die terug nieuw toe
        # refresh ook de score_view
        self.cirkel_sprites.clear()
        for c in self.model.cirkels:
            cv = CirkelView(c)
            self.cirkel_sprites.append(cv)

        self.score_view.refresh()

    def draw(self):
        # TODO 1b
        # teken de spritelist én de score_view
        self.cirkel_sprites.draw()
        arcade.draw_sprite(self.score_view)

    # TODO 4
    # Maak de methode die teruggeeft op welke cirkel geklikt is

    def get_cirkel_op(self, scherm_x: float, scherm_y: float) -> Cirkel | None:
        geraakte_cirkels = arcade.get_sprites_at_point((scherm_x, scherm_y), self.cirkel_sprites)
        if len(geraakte_cirkels) > 0:
            return geraakte_cirkels[0].model
        return None
