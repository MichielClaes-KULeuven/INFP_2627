from pyparsing import with_attribute

from my_pillow import MyPillow, start_my_arcade

def my_dambord(canvas: MyPillow, breedte, aantal_x, aantal_y):
    for y in range(aantal_y):
        for x in range(aantal_x):
            if (x+y) % 2 == 0:
                kleur = "white"
            else :
                kleur = "black"
            canvas.rectangle([x*breedte, y*breedte, (x+1)*breedte, (y+1)*breedte], fill=kleur)


if __name__ == "__main__":
    start_my_arcade(my_dambord, 60, 10,10, breedte=600, hoogte=600)