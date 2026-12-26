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


"""دالة للمثلت باستعمال الرموز """
def triangle_sym(opperation,Height,attempts,delay):
    for attempt in range(attempts):
        x=60
        for t in range(1,Height):
            space = " "*x
            if t%2 != 0:
                print(f"{space}{opperation*t}")
                time.sleep(delay)
                x-=1


                
        

        




# المتغيرات
running = True
note = "Note: Choose a number and symbol for the triangle to see its shape."


# الترحيب

print("     --- --- --- --- ---")
print("    |   Sum of numbers   |".upper())
print("     --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note)


"""ادخال الرقم من قبل المستخدم"""

while running:
    num = input("enter any integer number you want : ".title())
    if not num:
        error("please enter a number (integer)")
        continue
    try :
        num = int(num)
    except ValueError:
        error("please enter a number (integer)")
        continue
    if num <=0:
        error("please enter a positive number ")
        continue

    line("-",15,0.02)

    while True:
        opp = input("What is the symbol you want ? : ")
        if not opp:
            error("enter the symbol please")
            continue
        break

    line("~",20,0.05)

    """عرض النتائج"""

    animated_sentences("The shape of your triangle is :")
    triangle_sym(opp,num*2,num,0.05)
    print(" \n")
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



