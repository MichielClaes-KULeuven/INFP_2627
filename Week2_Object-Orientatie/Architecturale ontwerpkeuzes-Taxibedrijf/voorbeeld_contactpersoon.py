
class contactpersoon:
    naam: str
    telefoonnummer: str
    def __init__(self, telefoonnummer: str | int, naam: str):
        self.naam = naam
        if isinstance(telefoonnummer, int):
            telefoonnummer = str(telefoonnummer)

        self.telefoonnummer =telefoonnummer

    def get_telefoonnummer(self) -> str:
        return self.telefoonnummer