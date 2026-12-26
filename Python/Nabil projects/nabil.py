# المكتبات

import time
import sys
import os
import random
import math
import webbrowser
import pyperclip

# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    for x in range(rep):
        print(f"{form}",end = "",flush=True)
        time.sleep(delay)
    print(" ")

""" دالة خاصة لعرض حدوث خطا """

def error(show_error):
    lines = len(show_error)
    print("_"*lines)
    print(show_error.upper())
    line("-",lines,0.02)

""" دالة كتابة الجملة بمؤثرات بصرية"""

def animated_sentences(sentence,delay=0.05):
    for s in sentence:
        print(f"{s}",end = "",flush=True)
        time.sleep(delay)
    print(" ")


"""دالة شكر ووداع"""

def thanks(message="THANKS FOR USING OUR PROGRAM !!!"):
    print("¨¨"*10)
    for b in message:
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()

"""دالة عرض عنوان البرنامج"""

def welcome(word,opp="-",delay=0.02):
    n = 0
    for letter in word:
        n+=1
    print(f"{" "*20}{opp*n}")
    print(f"{" "*20}{word}")
    print(" "*20,end="",flush=True)
    for x in range(n):
        print(opp,end="",flush=True)
        time.sleep(delay)
    print(" \n")

"""دالة التحميل"""

def download(loding="Loading...",delay=0.02):
    x = ""
    space = [" " for s in range(11)]
    animated_sentences(loding,0.02)
    for d in range(101):
        print(f" [{x}{"".join(space)}] {d}%",end = "\r",flush=True)
        if str(d)[-1] == "0":
            x+="▮"
            space.pop()
        time.sleep(delay)
    print(" ")
    time.sleep(0.05)
# المتغيرات

run = True

# القوائم


#NABIL