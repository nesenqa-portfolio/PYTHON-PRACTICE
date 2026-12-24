#Timer set for days, hours, minutes and seconds



import time

mi_tiempo = int(input("Enter the time in seconds: "))

for x in range (mi_tiempo,0,-1):
    seconds = x%60
    minutes = int (x/60)%60
    hours = int(x/3600)%24
    days = int(x/(3600*24))
    print(f"{days:02}:{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)


print("TIME'S UP")