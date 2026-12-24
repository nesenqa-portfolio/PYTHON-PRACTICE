#piedra papel o tijera random para probabilidades de ganar, perder o empatar
#note for myself, gotta return when i dominate matplotlib and numpy for a better version of analysis of probabilities of winning, losing or drawing

import random

options = ("piedra","papel","tijera")


jugar = True


while jugar:
    player = None
    while player not in options:
        player = input("Elige piedra, papel o tijera, para ver soi le ganas a una máquina :p  : ").lower()

    computer = random.choice(options) #random.choice() allows us to select a random element from the tuple
    print("------------------------------------------------")
    print(f" Player : {player}   vs  ChatGPT : {computer} ")
    print("------------------------------------------------")

    if player == computer:
        print(f"Empate! Ambos eligieron {player}")
    elif player =="piedra" and computer == "tijera":
        print("Le ganaste a skynet, bien hecho :3")
    elif player =="papel" and computer == "piedra":
        print("Le ganaste a skynet, bien hecho :3")
    elif player == "tijera" and computer =="papel":
        print("Le ganaste a skynet, bien hecho :3")
    else:
        print("La IA tomó tu trabajo :(, perdiste")
    if not input(("Te gustaría jugar de nuevo? (S/N)")).upper() == "S": #fancy way of saving time for ifs
        jugar = False

print("GRACIAS POR JUGARRRR")