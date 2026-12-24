#Concession stand program

#dictionary to store the items and their prices

# disctionary.get(word) will return the value of the key if it exists, otherwise it will return None
# dictionary.items() will return key, value pairs of the dictionary

menu = {"Cremolada":6.00,
        "Cono Soft":3.00,
        "Frappe 12Oz":12.50,
        "Frappe 16Oz":15.00,
        "Flurry" : 8.00,
        "Bubble Tea": 12.50}

cart=[]
total=0

print("-------menu of laráh helados y más ---")
for key,value in menu.items():
    print(f"{key:20}: ${value:.2f}")

while True:
    food = input("Select an item(Q to quit):")
    if food == "Q":
        break
    elif menu.get(food) is not None:
        cart.append(food)


print("-------Your order is -------")
for food in cart:
    total += menu.get(food)
    print(f"{food:20}: ${menu.get(food):.2f}")

print()
print(f"Your Total Purchase is ${total:.2f}")