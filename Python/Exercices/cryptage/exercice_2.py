# hello world 


# المكتبات

import time
import sys
import os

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
    print(" ")


"""دالة شكر ووداع"""

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()


# المتغيرات
running_loop = True
note = "Note:change you number to ACCII number "


# الترحيب

print("    --- --- --- --- ---")
print("   |     ACCII code     |".upper())
print("    --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note,0.02)
print("_"*20)  
while running_loop:
    word = input("enter any word you want : ")
    if not word:
        error("please...enter a word !")
        continue

    print("~"*20)

    print("the ACCI code is :")

    line("_",10,0.05)

    for x in word:
        if x == " ":
            print(f"space = {ord(x)}")
        else:
            print(f"{x} = {ord(x)}")
        time.sleep(0.05)

    time.sleep(1)
    line("~",10,0.05)

    while True:
        user_restart = input("do you want to restart again ?\n\n - enter \"y\" to restart\n - enter anything else to exit\n\nenter here : ").lower()
        if not user_restart:
            error("please...Choose one of the two options")
            continue
        if user_restart == "y":
            print("_"*20)
            print("Restarting...")
            line("_",20,0.05)
            os.system("cls")
            break
        else:
            running_loop=False
            break

thanks()
        

