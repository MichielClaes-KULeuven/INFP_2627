import random
import math

from my_pillow import start_my_arcade, MyPillow

def my_drawing(canvas: MyPillow):
    canvas.text((10,10),"Hallo", font_size=20, fill="black")

    # 1. Stapsgewijs een gezicht bouwen (600x600 scherm)
    # Bounding box voor een cirkel met straal 200 rond middelpunt (300, 300)
    canvas.ellipse([100, 100, 500, 500], fill="yellow")  # Hoofd

    yield 0.5  # pauze van 0.5 seconden
    # Linkeroog: middelpunt (230, 250), straal 20
    canvas.ellipse([210, 230, 250, 270], fill="black")

    yield 0.5  # pauze van 0.5 seconden
    # Rechteroog: middelpunt (370, 250), straal 20
    canvas.ellipse([350, 230, 390, 270], fill="black")

    yield 1.5  # pauze van 0.5 seconden
    # Glimlach: boog van 20 tot 160 graden (onderste helft van de ovaal)
    canvas.arc([180, 250, 420, 450], start=20, end=160, fill="black", width=20)

    # 2. Voorbeeld van een gewone for-loop (onderaan het scherm, y rond 550)
    for x in range(100, 600, 100):
        yield 0.25  # pauze van 0.5 seconden
        # Cirkels met straal 15 rond (x, 550)
        canvas.ellipse([x - 15, 550 - 15, x + 15, 550 + 15], fill="red")

def is_binnen_cirkel(x, y, straal):
    afstand = math.sqrt((x - 300) ** 2 + (y - 300) ** 2)
    return afstand + straal < 200

def my_random_drawing(canvas: MyPillow):
    canvas.circle((300,300), 200, fill="blue")
    in_cirkel = True

    while in_cirkel:
        x = random.randint(100, 500)
        y = random.randint(100, 500)
        radius = random.randint(5, 25)
        in_cirkel = is_binnen_cirkel(x, y, radius)
        kleur = "green" if in_cirkel else "red"
        canvas.circle((x,y), radius, fill=kleur)
        yield 0.5

    canvas.text((275,275), "Gedaan", font_size=20, fill="white")


if __name__ == "__main__":
    start_my_arcade(my_drawing, breedte=600, hoogte=600)
    #start_my_arcade(my_random_drawing, breedte=600, hoogte=600)