import math
from random import random

from my_pillow import MyPillow, start_my_arcade
import random

def in_cirkel(middel_x, middel_y, straal):
    dx = middel_x - 250
    dy = middel_y - 250
    a = math.sqrt(dx**2 + dy**2)
    return a < 150+straal
    # if a < 150:
    #     return True
    # else:
    #     return False

def overlappende_cirkels(canvas: MyPillow):
    canvas.circle([250,250],150,fill="black")
    nog_in_cirkel = True
    while nog_in_cirkel:
        yield 0.5
        middel_x = random.randint(100,400)
        middel_y = random.randint(100,400)
        straal = 15
        if in_cirkel(middel_x, middel_y, straal):
            kleur = "green"
        else :
            kleur = "red"
            nog_in_cirkel = False
        canvas.circle([middel_x,middel_y],straal,fill=kleur)




if __name__ == "__main__":
    start_my_arcade(overlappende_cirkels, breedte=600, hoogte=600)