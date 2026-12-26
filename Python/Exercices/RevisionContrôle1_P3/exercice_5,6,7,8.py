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
def triangle_sym(opperation,Height,way,delay):
    x=1
    y=Height
    for t in range(Height):
        if way == "u":
            print(f"{opperation*x}")
            x+=1
        elif way == "d":
            print(f"{opperation*y}")
            y-=1
        time.sleep(delay)

"""دالة للمثلت باستعمال الارقام """

def triangle_num(Height,way,delay,shape):
    
    if shape == "1":
        if way == "u":
            x=""
            for t in range(1,Height):
                x+=str(t)
                print(f"{x}")
                time.sleep(delay)
        elif way == "d":
            while Height>=1:
                for t in range(1,Height):
                    print(f"{t}",end = "",flush=True)
                print("")
                time.sleep(delay)
                Height-=1
    elif shape == "2"   :
        if way == "u":
            for t in range(1,Height):
                print(str(t)*t)
                time.sleep(delay)
        if way == "d":
            for t in range((Height-1),0,-1):
                print(str(t)*t)
                time.sleep(delay)

                




# المتغيرات
running = True
note = "Note: Choose a number and symbol for the triangle to see its shape."


# الترحيب

print("     --- --- --- --- --- ---")
print("    |   Triangle formation   |".upper())
print("     --- --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note)

"""عملية ادخال المعطيات"""

while running :
    num = input("enter any integer number you want : ".title())
    if not num:
        error("please...enter a number (integer)")
        continue
    try:
        num = int(num)
    except ValueError:
        error("please...enter a number (integer)")
        continue
    if num <=0:
        error("please...enter a positive number")
        continue
    line("-",20,0.02)
    while True:
        symbol = input("Do you want the triangle to be shaped like numbers or symbols ? (n/s) : ".title()).lower()
        if not symbol or symbol not in ["s","n"]:
            error("Please choose one of the two options ")
            continue
        break
    line("-",20,0.02)
    if symbol == "s":
        while True:
            opp = input("What is the symbol you want ? : ")
            if not opp:
                error("enter the symbol please")
                continue
            break
    elif symbol =="n":
        while True:
            figure = input("""Do you want the triangle in 
            
                        1   (1)             1   (2)
                        12                  22
           this shape?  123  or this shape? 333 
                        1234                4444
                        12345               55555

            chooce one (1/2) : """)
            if not figure or figure not in ["1","2"]:
                error("Please choose one of the two options ")
                continue
            break
    line("-",20,0.02)
    while True:
        direction = input("What kind of mess do you want.Up or down ? (u/d) : ")
        if not direction or direction not in ["u","d"]:
            error("please enter the kind of mess")
            continue
        break

    """عرض النتائج"""
    line("~",20,0.05)
    animated_sentences("The shape of your triangle is :")
    if symbol == "s":
        triangle_sym(opp,num,direction,0.05)
    elif  symbol == "n":
        triangle_num((num+1),direction,0.05,figure)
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


        
    











            

