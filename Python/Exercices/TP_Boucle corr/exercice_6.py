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

x = 1
a = " "
note = "Note: If you enter the same number in multiple fields, the computer will consider the first number entered, and the subsequent entries will be the largest among the ten numbers entered."

# الترحيب

print("     --- --- --- ---")
print("    | Find Maximum |".upper())
print("     --- --- --- ---\n")
line("_",20,0.05)

"""عملية ادخال الارقام من قبل المستخدم وادخالها في قائمة numbers"""

for n in note:
    a+=n
    print(f"{a}",end = "\r")
    time.sleep(0.02)
a = " "
print(" \n")

while True:
    num = input(f"Enter the number {x}\nor enter the number \"0\" to stop the input process\nenter here : ")
    if not num:
        error()
        continue
    try:
        num = float(num)
    except ValueError:
        error()
        continue
    else:
        if num == 0 :
            if not numbers:
                print("_"*20)
                print("You have not entered any number yet !".upper())
                line("_",20,0.05)
                continue
            else:
                break
        elif num != 0:
            numbers.append(num)
            line("-",20,0.02)
            x+=1





"""عرض النتائج """

max_value = max(numbers)
position = numbers.index(max_value) + 1
line("_",20,0.05)

print(f"The largest number is : {max_value}, and its position is : {position}")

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


# Nabil

     

