# Encryption and Decryption Example
import string;   #to import alphabets without using a list of characters
alphabets = string.ascii_uppercase
code = input("Enter the code: ").upper()
key = int(input("Enter the key: "))
dec = ""
for i in code:
    if i in alphabets:
        z = alphabets.index(i)
        x = (z - key) % 26
        dec += alphabets[x]
    else:
        dec += i  # Leave non-alphabet characters unchanged
print("Decrypted code:", dec)


import string;
alphabets = string.ascii_uppercase
code = input("Enter the code: ").upper()
key = int(input("Enter the key: "))
dec = ""
for i in code:
    if i in alphabets:
        z = alphabets.index(i)
        x = (z + key) % 26
        dec += alphabets[x]
    else:
        dec += i  # Leave non-alphabet characters unchanged
print("Decrypted code:", dec)
                
        


