# hello world 


# المكتبات

import time

# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    copy_form = form
    for x in range(rep):
        print(f"{form}",end = "\r")
        form+=copy_form
        time.sleep(delay)
    print(" \n")

""" دالة خاصة لعرض حدوث خطا """

def error():
    print("_"*15)
    print("error...try again !!".upper())
    line("-",15,0.02)

# القوائم

numbers = []

# المتغيرات

x = 0
a = " "
b = "| "
note = "   Note: When you enter a number, the ten digits following the number you entered will be displayed."


# الترحيب

print("     --- --- --- ---")
print("    | Next Numbers  |".upper())
print("     --- --- --- ---\n")
line("_",20,0.05)

"""اعطاء ملاحظة للمستخدم بخصوص فكرة البرنامج"""

for n in note:
    a+=n
    print(f"{a}",end = "\r")
    time.sleep(0.02)
a = " "
print("\n")

"""عملية الادخال """

while True:
    num = input("Enter any integer number you want : ".title()) 
    if not num:
        error()
        continue
    try:
        num = int(num) # من الافضل ان يكون العدد صحيح و ليس عشري 

    except ValueError:
        error()
        continue
    break

"""عرض النتائج """

line("_",20,0.05)
num_min = num+1
num_max = num+11
for n in range(num_min,num_max):
    numbers.append(n)

print(f"The ten digits that follow the entered number are : \n",("¨¨"*10))
for number in numbers:
    if number == numbers[-1]:
        b+=f"{number}"
        print(b,end = " |")
    else:
        b+=f"{number}, "
        print(b,end = "\r")
    time.sleep(0.07)
print(" \n")
time.sleep(1)

""" رسالة شكر ووداع """

print("¨¨"*10)
bye = " "
for b in "THANKS FOR USING OUR PROGRAM !!!":
    print(f"{bye}",end = "\r")
    bye += b
    time.sleep(0.05)
bye = ""
print(" \n")

# good bye world 

#its me nabil



