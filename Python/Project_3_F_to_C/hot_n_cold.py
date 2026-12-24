
#Convertidor de celsius a fahrenheit y viceversa

unit = input("Is this temperature in Celsius or Fahrenheit? (C/F): ")
TEMP = float(input("Enter the temperature: "))
if unit.upper() == "C":
    TEMP = round((TEMP*9/5)+32,2)
    print(f"{TEMP} degrees Fahrenheit is the equivalent temperature.")
elif unit.upper() == "F":
    TEMP = round((TEMP-32)*5/9,2)
    print(f"{TEMP} degrees Celsius is the equivalent temperature.")
else:
    print(f"{unit} is not a polite thing to say in this program :3, please enter C or F next time")