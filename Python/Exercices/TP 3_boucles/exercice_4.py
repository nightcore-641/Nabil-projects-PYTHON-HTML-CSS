# hello world 


# المكتبات

import time
import sys
import os


#المتغيرات
running_loop=True
note = "Note: The first letter is the one whose number of occurrences in the sentence will be counted."

# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    for x in range(rep):
        print(f"{form}",end = "",flush=True)
        time.sleep(delay)
    print(" \n")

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
    print("")
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()

# القوائم
sentence = []



# الترحيب

print("    --- --- --- --- --- ---")
print("   |   𝐂𝐚𝐥𝐜𝐮𝐥𝐚𝐭𝐢𝐧𝐠 𝐥𝐞𝐭𝐭𝐞𝐫𝐬   |".upper())
print("    --- --- --- --- --- ---\n")

line("_",20,0.05)
animated_sentences(note,0.02)
print("_"*20)

while running_loop:
    while True:
        word = input("Enter the sentence word by word to complete the sentence,\nor enter \".\" to stop entering : ").lower()
        if word == ".":
            break
        if not word:
            error("please...enter a word !")
            continue
        line("-",15,0.02)
        sentence.append(word)

    if not sentence:
        error("You didn't write anything...repeat it again")
        continue

    else:
        line("~",20,0.05)

        first_letter = (sentence[0])[0:1]

        total_letters = 0
        for x in sentence:
            for y in x:
                if first_letter == y:
                    total_letters+=1


        print(f"The letter \"{first_letter}\" appears {total_letters} times")
        time.sleep(1)
        line("~",20,0.05)


    while True:
        user_restart = input("do you want to restart again ?\n\n - enter \"y\" to restart\n - enter anything else to exit\n\nenter here : ").lower()
        if not user_restart:
            error("please...Choose one of the two options")
            continue
        if user_restart == "y":
            sentence.clear()
            print("_"*20)
            print("Restarting...")
            line("_",20,0.05)
            os.system("cls")
            break
        else:
            running_loop=False
            break

"""رسالة شكر ووداع """

thanks()

# good bye world


# ꧁☬nabil☬꧂



        
    


    






