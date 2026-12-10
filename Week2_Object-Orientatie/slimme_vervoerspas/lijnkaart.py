import time
from enum import Enum

class RitStatus(Enum):
    GEWEIGERD = -1
    OK = 0
    NIEUWE_RIT = 1

class Lijnkaart():
    def __init__(self, naam, email):
        self.aantal_ritten = 10
        self.start_rit = 0
        self.laatste_scan = 0
        self.naam = naam
        self.email = email

    def scan(self):
        #self.aantal_ritten = 10   lezen & schrijven
        #self.start_rit = 0        lezen & schrijven
        self.laatste_scan = time.time()
        tijd_sinds_begin_rit = time.time() - self.start_rit
        # te_laat_gescand = tijd_sinds_begin_rit > 60*60
        te_laat_gescand = tijd_sinds_begin_rit > 5
        if te_laat_gescand:
            if self.aantal_ritten == 0:
                return RitStatus.GEWEIGERD
            else:
                self.aantal_ritten -= 1
                self.start_rit = self.laatste_scan
                return RitStatus.NIEUWE_RIT
        else:
            return RitStatus.OK

    def herlaad(self):
        self.aantal_ritten += 10

    def __repr__(self):
        return f"Kaart van {self.naam}; Aantal ritten: {self.aantal_ritten}; Laatste: {time.ctime(self.laatste_scan)}"


