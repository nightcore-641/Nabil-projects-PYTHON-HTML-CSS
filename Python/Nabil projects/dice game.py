# hello world 


# المكتبات

import time
import random 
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

def animated_sentences(sentence):
    for s in sentence:
        print(f"{s}",end = "",flush=True)
        time.sleep(0.05)
    print("\n")


"""دالة شكر ووداع"""

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()

# القوائم

dice_shape = ["⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]


# المتغيرات


note = "Note: Throw the dice...and rely on your luck to win"


# الترحيب

print("     --- --- --- ---")
print("    |  Dice game 🎲|".upper())
print("     --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note)

"""بدا المستخدم باللعب"""

while True:
    start = input("Do you want to start?\n\n - enter \"y\" to start.\n - enter anything else to exit.\n\nenter here : ").lower()
    if not start:
        error("please...Choose one of the two options")
        continue
    if start == "y":
        print("-"*10)
        print("start...")
        line("-",10,0.05)
        total_numbers = 0

        
    else:
        thanks()
        sys.exit()

        """عرض النتائج"""
    odd = 0
    even = 0

    for attempt in range(1,6):
        user_number = random.randint(1,6)
        for x in range(20):
            random_dice = random.choice(dice_shape)
            print(f"You rolled a : \"{random_dice}\"",end = "\r")
            time.sleep(0.05)
        if user_number == 1:
            print(f"You rolled a : \"{dice_shape[0]}\"")  
            animated_sentences(f"Your number is \"{user_number}\",It is an odd number")
            odd+=1  
        elif user_number == 2:
            print(f"You rolled a : \"{dice_shape[1]}\"")  
            animated_sentences(f"Your number is \"{user_number}\",It is an even number")
            even+=1 
        elif user_number == 3:
            print(f"You rolled a : \"{dice_shape[2]}\"")  
            animated_sentences(f"Your number is \"{user_number}\",It is an odd number")
            odd+=1 
        elif user_number == 4:
            print(f"You rolled a : \"{dice_shape[3]}\"")  
            animated_sentences(f"Your number is \"{user_number}\",It is an even number")
            even+=1  
        elif user_number == 5:
                print(f"You rolled a : \"{dice_shape[4]}\"")  
                animated_sentences(f"Your number is \"{user_number}\",It is an odd number")
                odd+=1            
        else:
            print(f"You rolled a : \"{dice_shape[5]}\"")  
            animated_sentences(f"Your number is \"{user_number}\",It is an even number") 
            even+=1            
        total_numbers+=user_number

    line("~",20,0.05)
    animated_sentences(f"The sum of the numbers I obtained is : \"{total_numbers}\"")
    animated_sentences(f"total even numbers is : \"{even}\"")
    animated_sentences(f"total odd numbers is : \"{odd}\"")

    if total_numbers >= 20:
        animated_sentences("Amazing! You're very lucky !!!".title())
    else:
        animated_sentences("Unfortunately, you were unlucky today.".title())

        """الاعادة التلقائية"""

    print("_"*20)
    print("continue playing ! ...".capitalize())
    line("_",20,0.05)
    continue

# good bye world 
#nabil



    







































