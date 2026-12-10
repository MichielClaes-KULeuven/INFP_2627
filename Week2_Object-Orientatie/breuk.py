class Breuk:
    def __init__(self, teller, noemer):
        self.teller = teller
        self.noemer = noemer

    def get_uitkomst(self):
        # uitkosmt = self.teller / self.noemer
        # return uitkosmt
        return self.teller / self.noemer

    def set_teller(self, teller):
        self.teller = teller

    def set_noemer(self, noemer):
        self.noemer = noemer

    def __repr__(self):
        return f"{self.teller} / {self.noemer} = {self.get_uitkomst()}"

    def __eq__(self, other):
        # if (self.get_uitkomst() == other.get_uitkomst()):
        #     return True
        # else:
        #     return False
        return self.get_uitkomst() == other.get_uitkomst()

    def __add__(self, other):
        return self.get_uitkomst() + other.get_uitkomst()
    def __sub__(self, other):
        return self.get_uitkomst() - other.get_uitkomst()