# hello world 


# المكتبات
import random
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
note = "Note:encryption your text for fun !"

# القواميس 
letters = {1: "a", 2: "b", 3: "c", 4: "d", 5: "e", 6: "f", 7: "g", 8: "h", 9: "i", 10: "j", 11: "k", 12: "l", 13: "m", 14: "n", 15: "o", 16: "p", 17: "q", 18: "r", 19: "s", 20: "t", 21: "u", 22: "v", 23: "w", 24: "x", 25: "y", 26: "z"}



# الترحيب

print("    --- --- --- --- ---")
print("   |     encryption     |".upper())
print("    --- --- --- --- ---\n")
line("_",20,0.05)


while running_loop:
    text = input("enter a text : ")
    if not text:
        error("please enter a text !")
        continue

    line("_",20,0.03)
    while True:
        encryption = input("1.encryption\n2.decryption\nchooce here :")
        if not encryption or encryption not in ["1","2"]:
            error("please....choose one")
            continue
        break

    line("~",20,0.05)
    print("the rsult is :",end="")
    for letter in text:
        ACCII_code_letter = ord(letter)
        if encryption == "1":
            plus_ACII_code_letter = ACCII_code_letter + 5
        else:
            plus_ACII_code_letter = ACCII_code_letter - 5
        new_latter = chr(plus_ACII_code_letter)
        print(new_latter,end="")
    print(" ")
    time.sleep(1)
    line("~",20,0.05)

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





x = random.shuffle













