# hello world 


# المكتبات

import time
import random
import sys

# المتغيرات


attempts = 7

note = "Note: Guess the random number.You only have 7 attempts."

# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    for x in range(rep):
        print(f"{form}",end = "",flush=True)
        time.sleep(delay)
    print(" \n")

""" دالة خاصة لعرض حدوث خطا """

def error():
    print("_"*15)
    print("error...try again !!".upper())
    line("-",15,0.02)

""" دالة كتابة الجملة بمؤثرات بصرية"""

def animated_sentences(sentence):

    for s in sentence:
        print(f"{s}",end = "",flush=True)
        time.sleep(0.05)
    print("\n")

def lose():
    animated_sentences("Sorry, your attempts have run out.")

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)

    print(" \n")
    sys.exit()


# القوائم

"""لا توجد قوائم ههههه"""


# الترحيب

print("    --- --- --- --- --- --")
print("    | number gussing game |".upper())
print("    --- --- --- --- --- --\n")
line("_",20,0.05)
animated_sentences(note)

"""رقم عشوائي """
random_num = random.randint(1,100)


"""توقع الرقم من طرف المستخدم"""

while attempts >0:
    num = input("guess an number between 1 and 100 : ")
    if not num:
        error()
        continue
    try:
        num = int(num)
    except ValueError:
        error()
        continue
    if  num<1 or num>100:
        print("-"*20)
        print("please...enter a number between 1 and 100 !".upper())
        line("-",20,0.02)
        continue
    
    else:
        if num > random_num:
            print("-"*10)
            attempts-=1
            print(f"too high !...The number of attempts remaining is \"{attempts}\"".title())
            line("-",10,0.05)
            continue
        elif random_num > num:
            print("-"*10)
            attempts-=1
            print(f"too low !...The number of attempts remaining is \"{attempts}\"".title())
            line("-",10,0.05)
            continue
        elif num == random_num:
            print("-"*10)
            print(f"correct ! you guessed the number in {7-attempts} tries")
            time.sleep(1)
            line("-",10,0.05)
            thanks()
            break
            
      
if attempts == 0:
    animated_sentences("Sorry, your attempts have run out.")
    animated_sentences(f"The correct number was  : {random_num}\n")
thanks()


# good bye world 
















    
