# hello world 


# المكتبات

import time
import random
import sys

# المتغيرات


running =True
note = "Note : The coefficient will be calculated based on the number you enter."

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

def animated_sentences(sentence):

    for s in sentence:
        print(f"{s}",end = "",flush=True)
        time.sleep(0.05)
    print("\n")

"""دالة للخروج من البرنامج"""

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)

    print(" \n")
    sys.exit()


# القوائم



# الترحيب

print("     --- --- --- ---")
print("    | Number factor |".upper())
print("     --- --- --- ---\n")
line("_",20,0.05)
animated_sentences(note)

"""ادخال المعلومات من طرف المستخدم"""

while running:
    num=input("enter any integer number you want : ".title())
    if not num:
        error("please enter a number (integer)")
        continue
    try:
        num = int(num)
    except ValueError:
        error("please enter a number (integer)")
        continue
    if num < 0:
        error("please enter a positive number")
        continue

    """عرض النتائج"""

    line("~",20,0.05)
    animated_sentences("The result of the operation is : ")
    y = f"{num}! = | "
    total=1
    if num == 0:
        print(f"0! = | 1 |\n")
    else:
        for x in range(1,(num+1)):
            if x<num:
                print(f"{y}{x} * ",end = "",flush=True)
            else:
                print(f"{x} = ",end = "",flush=True)
            y=""
            time.sleep(0.05)
            total*=x
        print(f"{total} |\n")
    time.sleep(1) 
    line("~",20,0.05)

    "الاعادة من طرف المستخدم"

    while True:
        user_restart = input("do you want to restart again ?\n\n - enter \"y\" to restart\n - enter anything else to exit\n\nenter here : ").lower()
        if not user_restart:
            error("please...Choose one of the two options")
            continue
        if user_restart == "y":
            print("_"*20)
            print("Restarting...")
            line("_",20,0.05)
            break
        else:
            running=False
            break
                
"""رسالة شكر ووداع""" 

thanks()


        





