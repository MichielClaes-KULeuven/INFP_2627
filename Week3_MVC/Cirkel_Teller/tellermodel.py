class TellerModel:
    aantal_clicks: int

    def __init__(self):
        self.aantal_clicks = 5

    def verhoog_teller(self):
        self.aantal_clicks += 1
        # self.aantal_clicks = self.aantal_clicks +1

    def reset(self):
        self.aantal_clicks = 0