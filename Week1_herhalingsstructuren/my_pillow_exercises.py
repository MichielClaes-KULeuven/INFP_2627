import random
from my_pillow import start_my_arcade, MyPillow


def for_oef1_laadbalk(canvas: MyPillow):
    x_start = 10
    y_start = 50

    # TODO: rest van de code

def for_oef2_trap(canvas: MyPillow):
    aantal_treden = 10
    trede_grootte = 40
    start_x = 50
    start_y = 450

    # TODO: rest van de code

def for_oef3_hoogtestaven(canvas: MyPillow):
    x_start = 10
    y_basis = 400

    # TODO: rest van de code

def for_oef4_groeiende_cirkels(canvas: MyPillow):
    x_pos = 20
    y_pos = 100

    # TODO: rest van de code

def for_oef5_wifi_logo(canvas: MyPillow):
    middelpunt_x = 300
    middelpunt_y = 500

    # TODO: rest van de code

###########
#  while  #
###########

def while_oef1_doelwit(canvas: MyPillow, straal):
    middelpunt_x = 300
    middelpunt_y = 300

    # TODO: rest van de code

def while_oef2_springende_bal(canvas: MyPillow):
    x = 50
    middelpunt_y = 300
    straal = 20

    # TODO: rest van de code


def while_oef3_spaarpot(canvas: MyPillow):
    totaal = 0
    doel = 300
    # TODO: rest van de code

def while_oef4_random_walk(canvas: MyPillow):
    x = 300
    y = 500
    straal = 5

    # TODO: rest van de code

def while_oef5_collatz(n):
    stap = n
    uitkomst = [n]

    # TODO: rest van de code

    return uitkomst

def while_oef5_collatz_grafisch(canvas: MyPillow, n):
    getallen = while_oef5_collatz(n)

    # TODO: rest van de code

#################
#  dubbele for  #
#################


def dubbele_for_oef1_piramide_cirkels(canvas: MyPillow):
    kleuren = ["red", "blue", "green", "yellow"]
    start_x_basis = 300
    start_y = 50
    straal = 20

    # TODO: rest van de code

def dubbele_for_oef2_dambord(canvas: MyPillow):
    canvas.rectangle([0, 0, 325, 325], fill="gray")

    vak_grootte = 40

    # TODO: rest van de code


def genereer_data_matrix():
    matrix = [[]]
    # TODO: rest van de code
    return matrix

def dubbele_for_oef3_2d_direct_lussen(canvas: MyPillow):
    matrix = genereer_data_matrix()

    # TODO: rest van de code

def dubbele_for_oef4_raster(canvas: MyPillow):
    vak_grootte = 50

    # TODO: rest van de code

# zet hieronder de gewenste oproep uit commentaart
if __name__ == "__main__":
    # for-lussen
    #start_my_arcade(for_oef1_laadbalk, breedte=800, hoogte=500, titel="laadbalk")
    #start_my_arcade(for_oef2_trap, breedte=800, hoogte=500, titel="trap")
    start_my_arcade(for_oef3_hoogtestaven, breedte=800, hoogte=500, titel="hoogtestaven")
    #start_my_arcade(for_oef4_groeiende_cirkels, breedte=800, hoogte=500, titel="groeiende cirkels")
    #start_my_arcade(for_oef5_wifi_logo, breedte=800, hoogte=500, titel="wifi logo")

    # while-lussen
    #start_my_arcade(while_oef1_doelwit, 333, breedte=800, hoogte=500, titel="doelwit")
    #start_my_arcade(while_oef2_springende_bal, breedte=800, hoogte=500, titel="springende bal")
    #start_my_arcade(while_oef3_spaarpot, breedte=800, hoogte=550, titel="spaarpot")
    #start_my_arcade(while_oef4_random_walk, breedte=800, hoogte=550, titel="random walk")
    #start_my_arcade(while_oef5_collatz_grafisch, 19, breedte=800, hoogte=550, titel="random walk")

    # dubbele for
    #start_my_arcade(dubbele_for_oef1_piramide_cirkels, breedte=800, hoogte=500, titel="piramide cirkels")
    #start_my_arcade(dubbele_for_oef2_dambord, breedte=800, hoogte=500, titel="dambord")
    #start_my_arcade(dubbele_for_oef3_2d_direct_lussen, breedte=800, hoogte=500, titel="2D matrix")
    #start_my_arcade(dubbele_for_oef4_raster, breedte=800, hoogte=500, titel="raster")
