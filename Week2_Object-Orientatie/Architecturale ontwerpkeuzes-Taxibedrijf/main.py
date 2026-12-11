from taxibedrijf import Passagier, Chauffeur, Taxi

if __name__ == "__main__":

    #test passagier
    p1 = Passagier("petra", "campus")
    print(p1)
    p1.bestemming = "thuis"
    print(p1)
    if p1.is_ingestapt():
        print("p1 is ingestapt.")
    else:
        print("p1 is nog niet ingestapt. Ze wacht nog op de taxi.")


    p2 = Passagier("moh", "kiewit")
    print(p2)
    if p2.is_ingestapt():
        print("p2 is ingestapt.")
    else:
        print("p2 is nog niet ingestapt. Ze wacht nog op de taxi.")

    #test chauffeur
    c1 = Chauffeur("jan")
    print(c1.vertrek_naar(p2))
    print(c1.vertrek_naar(p1))
    print(c1)
    c1.aankomst()
    print(c1.vertrek_naar(p1))
    print(c1)
    c1.aankomst()
    print(c1)

    #test taxi
    taxi = Taxi()
    taxi.stuur_naar_adres(c1, "peter", "Peperstraat")
    taxi.stuur_naar_adres(c1, "petra", "petrastraat")
    taxi.pik_passagier_op("Hechtel")


    print(str(c1.aantal_ritten))
    print(str(c1.))
