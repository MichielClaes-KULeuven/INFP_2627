# los eerst drie for-lussen op in de klasse HandEenN20


# grotendeels gegenereerd door AI
from eenentwintig import HandEen20

def main():
    aantal_handen = aantal_actieve_handen = 3
    handen = [HandEen20() for _ in range(aantal_handen)]
    huidige_hand = 0

    # Blijf rondes spelen zolang minstens één hand nog actief is (niet gestopt en niet dood)
    while aantal_actieve_handen > 0:
        hand = handen[huidige_hand]
        if not hand.is_dood() and not hand.gestopt:
            print(f"\nHand {huidige_hand+1}: {hand}")
            keuze = input("Wil je nog een kaart? (j/n): ").lower()

            if keuze == "j":
                hand.vraag_kaart()
                print(f"-> Nieuwe stand: {hand}")
                if hand.is_dood():
                    print(f"-> Hand is dood!")
                    aantal_actieve_handen = aantal_actieve_handen - 1
            else:
                hand.stop()
                print(f"-> Hand is gestopt.")
                aantal_actieve_handen = aantal_actieve_handen - 1

        huidige_hand = huidige_hand + 1
        if huidige_hand >= aantal_handen:
            huidige_hand = 0

    print("\n--- EINDSTAND ---")
    for i, hand in enumerate(handen):
        print(f"Hand {i+1}: {hand} -> Eindscore: {hand.score}")
        hand.print_alle_info()

if __name__ == "__main__":
    main()