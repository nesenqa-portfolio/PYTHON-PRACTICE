#this program will be used with the only purpose of having fun with friends in boardgames
import random
# we used this line to get the following parts for my art    print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
#● ┌ ─ ┐ │ └ ┘

#"┌──────────────┐"
#"│              │"
#"│              │"
#"│      ●       │"
#"│              │"
#"│              │"
#"└──────────────┘"


arte ={
    1:("┌──────────────┐",
       "│              │",
       "│              │",
       "│       ●      │",
       "│              │",
       "│              │",
       "└──────────────┘" ),
    2:("┌──────────────┐",
       "│              │",
       "│    ●         │",
       "│              │",
       "│        ●     │",
       "│              │",
       "└──────────────┘"),
    3:("┌──────────────┐",
       "│  ●           │",
       "│              │",
       "│       ●      │",
       "│              │",
       "│          ●   │",
       "└──────────────┘"),
    4:("┌──────────────┐",
       "│   ●      ●   │",
       "│              │",
       "│              │",
       "│   ●      ●   │",
       "│              │",
       "└──────────────┘"),
    5:("┌──────────────┐",
       "│  ●        ●  │",
       "│              │",
       "│       ●      │",
       "│              │",
       "│  ●        ●  │",
       "└──────────────┘"),
    6:("┌──────────────┐",
       "│  ●      ●    │",
       "│              │",
       "│  ●      ●    │",
       "│              │",
       "│  ●      ●    │",
       "└──────────────┘")
}

dice=[]
total=0
number_of_dices=int(input("HOw many dices ma fren ? :)   :"))
for i in range(number_of_dices):
    dice.append(random.randint(1,6))

#for i in range(number_of_dices):
#    for line in arte.get(dice[i]):
#        print(line)                     ---- this one for vertical display

for line in range(7):
    for i in dice:
        print(arte.get(i)[line],end="")
    print()

for i in dice:
    total+=i

print(f" total de la tirada = {total}")