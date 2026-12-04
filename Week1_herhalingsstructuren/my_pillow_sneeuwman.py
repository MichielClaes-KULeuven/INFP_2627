from my_pillow import start_my_arcade, MyPillow

def my_sneeuwman(canvas: MyPillow):
    #onderste bol
    canvas.ellipse((100,280,300,480),fill="white",outline="black",width=2)

    #De knopen van de onderste bol
    canvas.circle((200,350), radius=10 ,fill="black")
    canvas.circle((200,410), radius=10 ,fill="black")
    #middelste bol
    canvas.ellipse((125,160,275,310),fill="white",outline="black",width=2)
    canvas.circle((200,235), radius=10 ,fill="black")
    canvas.ellipse((145, 50, 255, 170), fill="white", outline="black", width=2)

    # Ogen
    canvas.ellipse((175, 85, 185, 95), fill="black")
    canvas.ellipse((215, 85, 225, 95), fill="black")

    canvas.polygon([(200,105),(245, 115), (200, 125)], fill="orange", outline="black")



if __name__ == "__main__":
    start_my_arcade(my_sneeuwman, breedte=600, hoogte=600)