# hello world 


# المكتبات

import time
import random
import os 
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

def result(res):
    line("-",20,0.02)
    animated_sentences(res)
    time.sleep(0.5)
    line("_",20,0.05)

"""دالة شكر ووداع"""

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()

# القوائم

tools = ["✊","✋","✌️"]


# المتغيرات
X = True
tool = None
space = " "
note = "Note:Choose one of the tools: rock,paper or scissors, and challenge the robot to win."

# الترحيب

print("     --- --- --- --- --- ---")
print("    |  Rock, Paper, Scissors |".upper())
print("     --- --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note)

"""ادخال المستخدم لرقم يدل على حجرة, ورقة او مقص"""


while X:
    """اختيار الكومبيوتر احد الادوات عشوائيا"""

    random_tool = random.choice(tools)
    
    tool = input("Enter the number of the tool you want :\n\n" \
    " 1.• Rock: ✊\n 2.• Paper: ✋\n 3.• Scissors: ✌️\n\nEnter the number here : ")
    if not tool:
        error("Please...enter a number from the list")
        continue
    try:
        tool = int(tool)
    except ValueError:
        error("Please...enter a number from the list")
        continue
    if tool not in range(1,4):
        error("Please...enter a number from the list")
        continue

    line("~",20,0.05)

    """عرض النتائج"""

    for x in range(4):
        print(f"{space*10}(robot) 🤜{space*5}🤛 (You)")
        time.sleep(0.3)
        os.system("cls")
        print(f"\n{space*10}(robot) 🤜{space*5}🤛 (You)")
        time.sleep(0.3)
        os.system("cls")

    if tool == 1:
        print(f"\n{space*10}(robot) {random_tool}{space*5}✊ (You)\n")
        if random_tool == "✊":
            result("A draw for both sides")
        elif random_tool == "✋":
            result("Unfortunately... I lost")
        else:
            result("Congratulations, you won!")
    elif tool == 2:
        print(f"\n{space*10}(robot) {random_tool}{space*5}✋ (You)\n")
        if random_tool == "✋":
            result("A draw for both sides")
        elif random_tool == "✌️":
            result("Unfortunately... I lost")
        else:
            result("Congratulations, you won!")
    else:
        print(f"\n{space*10}(robot) {random_tool}{space*5}✌️ (You)\n")
        if random_tool == "✌️":
            result("A draw for both sides")
        elif random_tool == "✊":
            result("Unfortunately... I lost")
        else:
            result("Congratulations, you won!")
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


# good bye world 
# Nabil







