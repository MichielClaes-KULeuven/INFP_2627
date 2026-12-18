import math
import random

class Cirkel:
    center_x: float
    center_y: float
    straal: int
    aantal_keer_gekozen: int
    score: int
    overlappend: bool

    def __init__(self, center_x: float, center_y: float):
        self.center_x = center_x
        self.center_y = center_y
        self.straal = 0
        self.aantal_keer_gekozen = 0
        self.score = 0
        self.overlappend = False

    def overlapt_met(self, other: Cirkel) -> bool:
        x2 = (self.center_x - other.center_x) ** 2
        y2 = (self.center_y - other.center_y) ** 2
        afstand = math.sqrt(x2 + y2)
        return afstand <= (self.straal + other.straal)

    def selecteer(self, waarde: int):
        self.straal = self.straal + waarde
        self.aantal_keer_gekozen += 1
        self.score = self.score + waarde * self.aantal_keer_gekozen

class CirkelSpel:
    cirkels: list[Cirkel]
    bezig: bool
    highscore: int
    te_plaatsen_getal: int

    def __init__(self, aantal: int = 0):
        self.highscore = 0
        self.reset(aantal)

    def add_cirkel(self, c: Cirkel | None = None):
        if c is None:
            x = random.uniform(0, 100)
            y = random.uniform(0, 100)
            c = Cirkel(x, y)
        self.cirkels.append(c)

    def plaats_getal_in_cirkel(self, doel: Cirkel):
        if not self.bezig:
            return
        doel.selecteer(self.te_plaatsen_getal)
        self.te_plaatsen_getal = random.randint(1, 9)
        if self.get_totaal_score() > self.highscore:
            self.highscore = self.get_totaal_score()
        if self.overlapt_ergens():
            self.bezig = False

    def plaats_getal(self, nummer: int):
        if nummer < 0 or nummer >= len(self.cirkels):
            return
        self.plaats_getal_in_cirkel(self.cirkels[nummer])

    def get_aantal_cirkels(self) -> int:
        return len(self.cirkels)

    def get_totaal_score(self) -> int:
        score = 0
        for c in self.cirkels:
            score = score + c.score
        return score

    def overlapt_ergens(self) -> bool:
        for c in self.cirkels:
            for d in self.cirkels:
                if c is not d and c.overlapt_met(d):
                    c.overlappend = True
                    d.overlappend = True
                    return True
        return False

    def reset(self, aantal: int = 0):
        self.cirkels = []
        self.bezig = True
        self.te_plaatsen_getal = random.randint(1, 9)

        for i in range(aantal):
            self.add_cirkel()
