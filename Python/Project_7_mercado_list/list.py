#shopping cart program

foods = []
prices = []
quantities = []
money = []
total = 0

while True:
    food = input ("Enter a food to buy (Q to quit or when you are done):")
    if food.upper() == "Q":
        break
    else:
        price = input (f"Enter the price of {food}:$")
        quantity = input (f"Enter the quantity of {food}:")
        foods.append(food)
        prices.append(float(price))
        quantities.append(float(quantity))

print("------YOUR PURCHASE ------")

for food in foods:
    print(food,end=" ")

for price, quantity in zip(prices, quantities):
    money.append(price * quantity)
for subtotal in money:
    total += subtotal

print()
print(f"Your total is: ${total:.2f}")