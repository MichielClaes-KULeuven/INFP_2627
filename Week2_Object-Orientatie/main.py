from breuk import Breuk

b1 = Breuk(teller= 5, noemer= 1)
b2 = Breuk(teller= 10, noemer= 2)
# print("Teller = " + str(b1.teller))
# print("Noemer = " + str(b1.noemer))


if (b1 == b2):
    print("Breuken zijn gelijk")
else:
    print("Breuken zijn niet gelijk")
if (b1 is b2):
    print("Breuken zijn hetzelfde object")
else:
    print("Breuken zijn niet hetzelfde object")



print(b1)
# print(f"Teller = {b1.teller}; noemer = {b1.noemer}; uitkomst = {b1.get_uitkomst()}")

b1.set_noemer(2)

print(b1)
# print(f"Teller = {b1.teller}; noemer = {b1.noemer}; uitkomst = {b1.get_uitkomst()}")

print(f"De som is {b1 + b2}")
print(f"Het verschil is {b1 - b2}")