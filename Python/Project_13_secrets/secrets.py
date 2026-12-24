import random
import string

chars = " "+string.ascii_letters+string.punctuation+string.digits
chars = list(chars)
key = chars.copy()

random.shuffle(key)

#encryptonite

plain_text_to_keep=input("Enter your secret:  ")
cipher_text =""

for letter in plain_text_to_keep:
    index = chars.index(letter)
    cipher_text+=key[index]

print(f"SECRET TO HIDE : {plain_text_to_keep}")
print(f"ENCRYPTONITED SECRET, EVEN SUPERMANvisionPROOF WUAJAJA :  {cipher_text}")

#decryptonite (the master key wuao!)

plain_text_to_keep=" "
cipher_text =input("Enter your cipher text to solve:  ")

for letter in cipher_text:
    index = key.index(letter)
    plain_text_to_keep+=chars[index]

print(f"OK sir, we are ready to solve this shi: {cipher_text}")
print(f"Ur original will was to say this :O :  {plain_text_to_keep}")

