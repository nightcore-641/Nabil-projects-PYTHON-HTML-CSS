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
note = "Note:Choose any number and the sum of the numbers from 1 to that 1/number .sum = 1/1 + 1/2 + 1/3... = 1/n"


# الترحيب

print("     --- --- --- --- ---")
print("    |   Sum of numbers   |".upper())
print("     --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note,0.02)

"""عملية ادخال الرقم من قبل المستحدم"""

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

    y = " | "
    total = 0

    line("~",20,0.05)
    animated_sentences(f"The sum of the numbers from 1 to {num} is :")  

    """علمية الحساب و اظهار النتائج"""

    for x in range(1,(num+1)):
        if x != num:
            print(f"{y}1/{x} + ",end = "",flush=True)
        else:
            print(f"1/{x} = ",end = "",flush=True)
        y=""
        total+=1/x
        time.sleep(0.02)
        
        
    print(f"{sum:.4f} | ")

    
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
            break
        else:
            X=False
            break

"""رسالة شكر ووداع"""

thanks()

# good bye
# nabil

