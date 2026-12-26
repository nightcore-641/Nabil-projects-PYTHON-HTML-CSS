# variables 
underscore = "_"
minus = "-"
j = " "
# Libraries
import random
import time
import math
false = False

print("      --- --- ---")
print("     -- welocme -- ".upper())
print("      --- --- ---\n")
print("________________________\n")
print("      Text size ".title())
while True:
    for y in range(20):
        print(f"{underscore}",end = "\r")
        time.sleep(0.05)
        underscore+="_"
    print(" ")
    underscore = "_"
    print(" ")
    text = input("write a text : ".title())
    len_text = len(text)
    if not text:
        print("________________________\n")
        print("  You left the text field blank...try again !".upper())
        continue
        
    print(" ")
    for x in range(20):
        print(f"{minus}",end = "\r")
        time.sleep(0.05)
        minus+="-"
    print(" ")
    minus = "-"
    print(" ")
    print("What do you want :\n\n1. the number of characters\n\n2. the number of bytes required\n\n3. the number of bits required\n\n4. ACCII number\n\n5. binary")
    print("________________________\n")
    choice = input("enter the choice : ".title())
    if not choice:
        print("________________________\n")
        print("  You left the choice field blank...try again !".upper())
        continue
    if choice == "1":
        print("________________________")
        print(" Displaying the number of characters...")
        for y in range(20):
            print(f"{underscore}",end = "\r")
            time.sleep(0.05)
            underscore+="_"
        print(" ")
        underscore = "_"
        print(" ")
        print(f"the number of characters is : {len_text}")
        time.sleep(1)

    elif choice == "2":
        print("________________________")
        print(" Displaying the number of bytes required...")
        for y in range(20):
            print(f"{underscore}",end = "\r")
            time.sleep(0.05)
            underscore+="_"
        print(" ")
        underscore = "_"
        print(" ")
        bytes_required = len_text*8
        print(f"the number of bytes required is : \"{bytes_required}\" byte")
        time.sleep(1)

    elif choice == "3":
        print("________________________")
        print(" Displaying the number of bites required...")
        for y in range(20):
            print(f"{underscore}",end = "\r")
            time.sleep(0.05)
            underscore+="_"
        print(" ")
        underscore = "_"
        print(" ")
        bites_required = len_text
        print(f"the number of bites required is : \"{bites_required}\" bite")
        time.sleep(1)

    elif choice == "4":
        print("________________________")
        print(" Displaying ACCII number...")
        for y in range(20):
            print(f"{underscore}",end = "\r")
            time.sleep(0.05)
            underscore+="_"
        print(" ")
        underscore = "_"
        print(" ")
        for a in text:
            y = ord(a)
            print(f"{a} = {y}")
            time.sleep(0.05)
        time.sleep(1)
 
    elif choice == "5":
        print("________________________")
        print(" Displaying binary...")
        for y in range(20):
            print(f"{underscore}",end = "\r")
            time.sleep(0.05)
            underscore+="_"
        print(" ")
        underscore = "_"
        print(" ")
        b = " "
        for a in text:
            c = bin(ord(a))
            e = c[2:]
            print(f"{b} ",end = "\r")
            b+=e+" "
            time.sleep(0.1)
        print(" ")
        time.sleep(1)
 
        
        