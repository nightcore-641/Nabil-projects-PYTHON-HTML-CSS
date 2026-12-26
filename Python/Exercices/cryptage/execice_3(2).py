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

note = "Note: This is a program for encryption and decryption.enjoy !"

# القوائم
letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]
encryption_key = [
    'q', 'm', 'z', 'a', 'x', 'b', 'w',
    'e', 'r', 't', 'y', 'u', 'i', 'o',
    'p', 's', 'd', 'f', 'g', 'h', 'j',
    'k', 'l', 'c', 'v', 'n'
]
# الترحيب

print("    --- --- --- --- --- --- ---")
print("   |    Encryption software    |".upper())
print("    --- --- --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note,0.02)
print("_"*20)  


while True:
    text = input("enter any text you want : ").lower()
    if not text:
        error("You haven't written anything. Try again !")
        continue

    line("_",20,0.02)

    while True:
        choose = input("what do want ?\n1.Encryption\n2.Decryption\nchooce here :")
        if not choose or choose not in ["1","2"]:
            error("Please..choose one of the two options !")
            continue
        break

    line("~",20,0.05)

    animated_sentences("the result is : ")
    print("-"*20)
    if choose == "1":
        for letter in text:
            if letter in letters:
                position_letter = letters.index(letter)
                print(encryption_key[position_letter],end = "",flush=True)
            else:
                print(letter,end = "",flush=True)
            time.sleep(0.05)

    else:
        for letter in text:
            if letter in encryption_key:
                position_letter = encryption_key.index(letter)
                print(letters[position_letter],end = "",flush=True)
            else:
                print(letter,end = "",flush=True)
            time.sleep(0.05)
    print(" ")
    time.sleep(1)
    line("~",20,0.05)
    while True:
        restart = input("do you want to restart again ?\n1.Yes\n2.No\nchoose here : ")
        if not restart or restart not in ["1","2"]:
            error("Please..choose one of the two options !")
            continue

        if restart == "1":
            print("-"*20)

            for r in range(101):
                print(f"Restarting...({r}%)",end = "\r",flush=True)
                time.sleep(0.01)
            
            print(" ~~~~~~ Done ~~~~~~")
            print("-"*20)
            time.sleep(1)
            os.system("cls")
            break
        else:
            thanks()

















