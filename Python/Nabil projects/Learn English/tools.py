# المكتبات

import time
import sys
import os
import random

# المتغيرات

run = True
note = ">>> Note : Write \'n\' for unkowing the answer(just 5 attemps), \'q\' for quit the programm <<<"
score = 0
attemps = 5


# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    for x in range(rep):
        print(f"{form}",end = "",flush=True)
        time.sleep(delay)
    print(" ")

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

"""دالة ترحيب"""

def welcome():
    print("       --- --- --- ---")
    print("     |  Learn English  |")
    print("       --- --- --- ---")


"""دالة شكر ووداع"""

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()

"دالة لاستخراج بيانات الملف"

def info():
    with open(r"2500 English Words.txt","r",encoding="utf-8") as en_ar_words:
        first_line = en_ar_words.readline()
        first_line_list = first_line.split()
    return first_line_list

"""دالة لنقل الاجوبة الصحيحة"""


def cut():
    with open(r"2500 English Words.txt","r",encoding="utf-8") as en_ar_words:
        first_line = en_ar_words.readline()
        first_line_list = first_line.split()
        all_lines = en_ar_words.read()
        all_lines_list = all_lines.splitlines()
        new_all_lines = ""
        for line in all_lines_list:
            new_all_lines += line + "\n"
    with open(r"2500 English Words.txt","w",encoding="utf-8") as en_ar_words:
        en_ar_words.write(new_all_lines)
    with open(r"savedwords.txt","a",encoding="utf-8") as save:
        save.write(first_line)



