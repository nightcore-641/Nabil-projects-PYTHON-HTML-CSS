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
X = True
note = "Note:Choose any number and the sum of the numbers from 1 to that number.And each number will be raised by 2"


# الترحيب

print("     --- --- --- --- ---")
print("    |   Sum of numbers   |".upper())
print("     --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note,0.03)

"""ادخال الرقم من طرف المستخدم"""

while X:
    num = input("enter any integer number you want : ".title())
    if not num:
        error("please...enter a number ")
        continue
    try:
        num = int(num)
    except ValueError:
        error("please...enter a number (integer)")
        continue
    if num<=0:
        error("please...enter a positive number")
        continue

    line("~",20,0.05)
    animated_sentences(f"The sum of the numbers from 1 to {num} is :")

    """"عملية الحساب"""

    y = " | "
    sum = 0
    for x in range(1,(num+1)):
        if x != num:
            print(f"{y}{x}^2 + ",end = "",flush=True)
        else:
            print(f"{y}{x}^2 = ",end = "",flush=True)
        y=""
        time.sleep(0.05)
        sum+= (x**2)
    print(f"{sum} |")


    
    time.sleep(1)
    line("~",20,0.05)

    """الاعادة او الخروج"""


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
            X=False
            break

"""رسالة شكر ووداع """

thanks()

# good bye
# its me nabil
