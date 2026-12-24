#Weight converter

weight= float(input("Enter the module of the weight:   "))
unit = input("Kilograms or Pounds? (K or P):  ")

if unit.upper() == "K":
    weight = weight * 2.20462
    print(f"Your weight is {round(weight,2)} {'Pounds' if unit.upper() == 'K' else 'Kilograms'}")
elif unit.upper() == "P":
    weight = weight / 2.20462
    print(f"Your weight is {round(weight,2)} {'Pounds' if unit.upper() == 'K' else 'Kilograms'}")
else:
    print(f"{unit} is not the correct choice ma dear friend, please only use K or P")


