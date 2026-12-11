import random

class Kaart:
    def __init__(self):
        self.nummer = random.randrange(1, 14)
        self.telt_aas_als11 = True

    def get_waarde(self):
        if self.nummer == 1:
            if self.telt_aas_als11:
                return 11
            else:
                return 1
        elif self.nummer < 10:
            return self.nummer
        else:
            return 10

    def converteer_aas(self):
        self.telt_aas_als11 = False

    def __repr__(self):
        return f"{self.nummer} telt als {self.get_waarde()}"

class HandEen20:
    def __init__(self):
        self.kaarten = []
        self.gestopt = False
        self.score = 0

    def vraag_kaart(self):
        if not self.gestopt and not self.is_dood():
            self.kaarten.append(Kaart())
            self.herbereken_score()

    def herbereken_score(self):
        self.score = self.get_basis_score()

        if self.score > 21:
            self.probeer_aas_om_te_ruilen()
            self.score = self.get_basis_score()
            if self.score > 21:
                self.score = -1

        if 0 < self.score < 21 and len(self.kaarten) >= 7:
            self.score = 21


    def stop(self):
        self.gestopt = True

    def is_dood(self):
        return self.score == -1

    def __repr__(self):
        if self.gestopt:
            return f"{self.score} met {len(self.kaarten)} kaarten (gestopt)"
        else:
            return f"{self.score} met {len(self.kaarten)} kaarten"

    def get_basis_score(self):
        #TODO 1: gebruik list comprehension om de waarde van alle kaarten op te tellen
        return 0

    def probeer_aas_om_te_ruilen(self):
        # TODO: 2 gebruik een for-lus om alle kaarten te doorlopen.
        #      zodra je een kaart tegenkomt die 1 is én als 11 telt,
        #      moet je die kaart converteren naar 1 én stoppen met de functie.
        #                Doe hiervoor een return (zonder waarde achter de return)
        pass

    def print_alle_info(self):
        print(self)
        #TODO 3: schrijf een for die elke kaart print
