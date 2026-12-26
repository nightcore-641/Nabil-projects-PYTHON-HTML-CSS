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
running_loop = True
note = "Note:Enter a number, then the sequential sum will be displayed based on the addition method you choose."


# الترحيب

print("    --- --- --- --- --- ---")
print("   |    𝑺𝒖𝒎 𝒐𝒇 𝒏𝒖𝒎𝒃𝒆𝒓𝒔    |".upper())
print("    --- --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note,0.02)
print("_"*20)

"""ادخل الرقم طرف المستخدم"""

while running_loop:
    num = input("anter any number you want (integer and positive) : ".title())
    if not num :
        error("please...enter a number (positive and inerger)! ")
        continue
    try:
        num = int(num)
    except ValueError:
        error("please...enter a number (integer)!")
        continue
    if num<=0:
        error("please...enter a positive number !")
        continue

    line("-",15,0.04)

    """اختيار طريقة الجمع من قبل المستخدم"""

    while True:
        method = input("""What collection method would you like?
        
 1)  1 + 1/2 + 1/3 + ... + 1/N
 2)  1-1/2+1/4-1/6…..1/N
 3)  1+x+x²/2+…….+xn/n
 4)  1+x+x²+…..+xn

Choose one of them (1/2/3/4) : """)

        if (not method) or (method not in ["1","2","3","4"]):
            error("please...Choose one of the options !")
            continue
        else:
            break

    """الحساب و اظهار النتائج"""

    line("~",20,0.05)

    animated_sentences("The serial sum is :")

    y = " | "
    total = 0
    running="on_1"

    if method == "1":
        for x in range(1,(num+1)):
            if x == num:
                print(f"1/{x} = ",end="",flush=True)
            else:
                print(f"{y}1/{x} = ",end="",flush=True)
            y=""
            total+=1/x
            time.sleep(0.05)
        print(f"{total:.2f} | ")

    elif method == "2":

        for x in range(1,num+1):
            if x == 1:
                print(f"{y}{x} - ",end="",flush=True)
                total+=1
            elif x == num and running == "on_1":
                print(f"1/{x} = ",end="",flush=True)
                total-=1/x
                break
            elif x == num and running == "on_2":
                print(f"1/{x} = ",end="",flush=True)
                total+=1/x
                break
            elif x%2 == 0:
                if running == "on_1":
                    print(f"1/{x} + ",end="",flush=True)
                    total-=1/x
                    running = "on_2"
                elif running == "on_2":
                    print(f"1/{x} - ",end="",flush=True)
                    total+=1/x
                    running = "on_1"
                time.sleep(0.05)
            else:
                continue
        print(f"{total:.2f} |")

    elif method in ["3","4"]:
        while True:
            num2 = input("wait !!! anter the sec number you want (integer and positive) : ".title())
            if not num2 :
                error("please...enter a number (positive and inerger)! ")
                continue
            try:
                num2 = int(num2)
            except ValueError:
                error("please...enter a number (integer)!")
                continue
            if num2<=0:
                error("please...enter a positive number !")
                continue
            break
        line("-",15,0.04)

        if method == "3":


            for x in range(1,num+1):
                if x == 1:
                    print(f"{y}{x} + {num2} + ",end="",flush=True)
                    total+=  (1 + num2)
                    continue
                elif x == num:
                    print(f"({num2}^{x})/{x} = ",end="",flush=True)
                    total+=(num2**x)/x
                    break


                print(f"({num2}^{x})/{x} + ",end="",flush=True)
                total+=(num2**x)/x
                time.sleep(0.05)
            print(f"{total:.2f} | ")

        else:
            for x in range(1,num+1):
                if x == 1:
                    print(f"{y}{x} + {num2} + ",end="",flush=True)
                    total+=  (1 + num2)
                    continue
                elif x == num:
                    print(f"({num2}^{x}) = ",end="",flush=True)
                    total+=(num2**x)
                    break


                print(f"({num2}^{x}) + ",end="",flush=True)
                total+=(num2**x)
                time.sleep(0.05)
            print(f"{total:.2f} | ")


    print("\n")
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
            os.system("cls")
            break
        else:
            running_loop=False
            break

"""رسالة شكر ووداع """

thanks()

# good bye world


# ꧁☬nabil☬꧂

            











                
            

        




