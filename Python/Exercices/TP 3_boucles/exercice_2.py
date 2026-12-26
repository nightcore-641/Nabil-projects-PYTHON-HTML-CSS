# hello world 


# المكتبات

import time
import sys

#المتغيرات

all_prime_numbers = ""
note = "Note:The input number will be identified as either a prime number or not.EX : All prime numbers from 1 to 10 are :"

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

"""دالة لتحديد العدد الاولي """

def test(number,run):
    global all_prime_numbers
    if number <=1:
        if run == True:
            animated_sentences("neither prime nor composite",0.03)
            return
    walls = int(number ** 0.5)
    for n in range(2,walls+1):
        if number%n == 0:
            if run == True:
                animated_sentences(f"the number {number} is not a prime number",0.03)
            break
    else:
        if run == True:
            animated_sentences(f"the number {number} is a prime number",0.03)
        all_prime_numbers += f"{str(number)} "



# الترحيب

print("    --- --- --- --- --- ")
print("   |   𝕡𝕣𝕚𝕞𝕖 𝕟𝕦𝕞𝕓𝕖𝕣    |".upper())
print("    --- --- --- --- --- \n")

line("_",20,0.05)

"""اظهار جميع الاعداد الاولية من 1 الى 100"""

animated_sentences(note,0.02)
for apn in range(1,101):
    test(apn,False)
animated_sentences(all_prime_numbers)


print("_"*20)

"""ادخل الرقم من قبل المستخدم"""

while True:
    num = input("enter any number you want (integer)\nor enter \"q\" to exit : ").lower()
    if not num:
        error("please...enter a number !")
        continue


    if num == "q":

        """رسالة شكر ووداع """

        thanks()

    try:
        num = int(num)
    except ValueError:
        error("please...inter a number !")
        continue

    """عرض النتائج"""

    print(" ") ; print("-"*30)
    test(num,True)
    line("-",30,0.02)

    




# good bye world


# ꧁☬nabil☬꧂
