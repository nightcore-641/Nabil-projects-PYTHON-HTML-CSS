# hello world 


# المكتبات

import time
import sys
# المتغيرات
num = None
x = 0
a = " "


# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    copy_form = form
    for x in range(rep):
        print(f"{form}",end = "\r")
        form+=copy_form
        time.sleep(delay)
    print(" \n")

""" دالة خاصة لعرض حدوث خطا """

def error():
    print("_"*15)
    print("error...try again !!".upper())
    line("-",15,0.02)

def animated_sentence(sentence):
    space = " "
    for s in sentence:
        space+=s
        print(f"{space}",end="\r")
        time.sleep(0.02)
    print("\n")


# القوائم

units = [0,2,4,5,6,8]
units2 = [2,3,5,7]

# الترحيب

print("     --- --- --- ---")
print("    | Prime number |".upper())
print("     --- --- --- ---\n")
line("_",20,0.05)

"""ادخال الرقم من طرف المستخدم"""

while True:
    
    num = input("Enter any integer number you want : ".title())
    if not num:
        error()
        continue
    try:
        num = int(num)
    except ValueError:
        error()
        continue
    break

line("_",20,0.05)

"""عمليات حسابية """



unit_num = num%10
z = x%3

"""عرض النتائج """

if num == 1:
    animated_sentence(f"The number \"{num}\" is a multiplicative neutral element.")
    animated_sentence("That is, it is not a prime or complex number.")
elif num<=0:
    animated_sentence(f"This number {num} not a prime or complex number.")  
elif (num in units2):
    animated_sentence(f"This number \"{num}\" is a prime number")
elif  (unit_num in units) or (z==0):
    animated_sentence(f"This number \"{num}\" is a Complex number")


time.sleep(1)
print("^"*34)

"""رسالة شكر ووداع"""
while True:
        for b in "THANKS FOR USING OUR PROGRAM !!!":
            a+=b
            print(f"{a}",end = "\r")
            time.sleep(0.05)
        print(" ")
        line("^",34,0.02)
        sys.exit()







# good bye world 
#nabil