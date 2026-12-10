import time
from lijnkaart import Lijnkaart

if __name__ == '__main__':
    kaart1 = Lijnkaart(naam="Michiel", email="michiel.claes@kuleuven.be")
    print(kaart1)
    kaart1.scan()
    print(kaart1)
    kaart1.scan()
    print(kaart1)
    #"een uur later"
    time.sleep(10) #Je kan hier beter een yield voor gebruiken
    kaart1.scan()
    print(kaart1)

