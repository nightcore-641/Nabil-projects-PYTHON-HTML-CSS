# hello world 


# المكتبات

import time
import sys
import os


#المتغيرات
running_loop=True
note = "Note: The students' overall average will be displayed."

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



# الترحيب

print("    --- --- --- --- --- ")
print("   |   𝓢𝓽𝓾𝓭𝓮𝓷𝓽 𝓻𝓪𝓽𝓮   |".upper())
print("    --- --- --- --- --- \n")

line("_",20,0.05)
animated_sentences(note,0.02)
print("_"*20)

"""ادخال اعداد الطلاب من قبل المستخدم"""

while running_loop:
    students_num = input("How many students do you want to admit ? : ")
    if not students_num:
        error("please...enter the number of students !")
        continue
    try:
        students_num = int(students_num)
    except ValueError:
        error("please...enter the number of students (integer number) !")
        continue
    if students_num <= 0:
        error("please...enter the number of students (positive number) !")
        continue

    line("_",20,0.05)
    grades = []

    """ادخال نتائج الطلاب من قبل المستخدم"""

    for student in range(1,students_num+1):
        while True:
            grade = input(f"What is the average grade of student number {student}? : ")
            if not grade:
                error("Please...enter the student's grade !")
                continue
            try:
                grade = float(grade)
            except ValueError:
                error("Please...enter the student's grade !")
                continue
            if grade < 0:
                error("Please...enter the student's grade (positive number) !")
                continue
            break
        line("-",15,0.02)
        grades.append(grade)

    """حساب المعدل الاجمالي"""

    total_rate = sum(grades)/students_num

    """عرض النتائج"""

    line("~",20,0.05)
    animated_sentences(f"The overall average of the students is : \"{total_rate:.2f}\"")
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



    
    

    
