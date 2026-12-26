# hello world 


# المكتبات

import time
import sys

# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    for x in range(rep):
        print(f"{form}",end = "",flush=True)
        time.sleep(delay)
    print(" ")

""" دالة خاصة لعرض حدوث خطا """

def error(show_error):
    print("_"*15)
    print(show_error.upper())
    line("-",15,0.02)

""" دالة كتابة الجملة بمؤثرات بصرية"""

def animated_sentences(sentence,delay=0.05):
    for s in sentence:
        print(f"{s}",end = "",flush=True)
        time.sleep(delay)
    print("\n")


"""دالة شكر ووداع"""

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()


# المتغيرات

note = "Note:change your number to binary,oct or hex"


# الترحيب

print("    --- --- --- ---")
print("   |    changer    |".upper())
print("    --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note,0.02)
print("_"*20)  

while True:
    num = input("enter any number you want\nor enter \"q\" to exit : ")
    if not num:
        error("please...enter a number !")
        continue
    if num == "q":
        print("\n")
        thanks()

    try:
        num = int(num)
    except ValueError:
        error("please...enter a number (integer number) !")
        continue

    

    line("_",20,0.05)
    while True:
        change = input("what do you to convert it into :\n1.banary\n2.oct\n3.hexadecimal\nenter here : ")
        if not change or change not in ["1","2","3"]:
            error("please...choose one !")
            continue
        break

    line("~",20,0.05)
    print("the result is : ",end ="")

    if change == "1":
        result = bin(num)[2:]

    elif change == "2":
        result = oct(num)[2:]
    else:
        result = hex(num)[2:]

    print(result,end = "\n")
    line("~",20,0.05)










