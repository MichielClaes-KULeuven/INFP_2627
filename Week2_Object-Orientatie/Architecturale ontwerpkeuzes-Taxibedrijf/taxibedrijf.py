'''
    Passagier is de onderste klasse
    De Chauffeur kan een passagier hebben
    De Taxi heeft een chauffeur (die een passagier kan hebben)
    Het taxibedrijf (niet uitgewerkt) heeft één taxi en verschillende chauffeurs.
'''

class Passagier:
    def __init__(self, naam: str | None, adres: str):
        self.naam = naam
        self.vertrek = adres
        self.bestemming = None  # bij de oproep kennen we de bestemming nog niet

    def is_ingestapt(self):
        return self.bestemming is not None

    def __repr__(self):
        if self.bestemming is None:
            return f"Passagier {self.naam} in {self.vertrek}"
        else:
            return f"Passagier {self.naam} op weg naar {self.bestemming}"


class Chauffeur:
    aantal_ritten: int

    def __init__(self, naam: str):
        self.naam = naam
        self.passagier = None
        self.aantal_ritten = 0

    def vertrek_naar(self, passagier:Passagier):
        if self.passagier is None:
            self.passagier = passagier
            return True
        else:
            return False

    def aankomst(self):
        self.passagier = None
        self.aantal_ritten = self.aantal_ritten + 1

    def __repr__(self):
        basis = f"Chauffeur {self.naam} met {self.aantal_ritten} ritten."
        if self.passagier is None:
            return basis + " Heeft momenteel geen klant."
        else:
            return basis + f" Onderweg met {self.passagier}"


class Taxi:
    def __init__(self):
        self.aantal_ritten = 0
        self.chauffeur = None

    def stuur_naar_adres(self, chauffeur: Chauffeur, naam: str | None, adres: str) -> bool:
        return self.stuur_naar_passagier(chauffeur,
                                         Passagier(naam, adres))

    def stuur_naar_passagier(self, chauffeur: Chauffeur, passagier: Passagier) -> bool:
        if self.chauffeur is not None and chauffeur != self.chauffeur:
            return False
        elif chauffeur.vertrek_naar(passagier):
            self.chauffeur = chauffeur
            return True
        else:
            return False

    def pik_passagier_op(self, bestemming: str):
        self.chauffeur.passagier.bestemming = bestemming

    def aankomst_op_bestemming(self):
        self.chauffeur.aankomst()
        self.aantal_ritten = self.aantal_ritten + 1

    def aankomst_in_centrale(self):
        self.chauffeur = None

    def get_bestemming(self) -> str:
        if self.chauffeur is None:
            return "In centrale"
        elif self.chauffeur.passagier is None:
            return "Naar centrale"
        elif self.chauffeur.passagier.bestemming is None:
            return f"Op weg naar {self.chauffeur.passagier}"
        else:
            return f"Met klant naar {self.chauffeur.passagier.bestemming}"

    def __repr__(self):
        return "TODO"


