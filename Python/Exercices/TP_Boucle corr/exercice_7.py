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

def download_animation():
    print(" ")
    for d in range(101):
        print(f" --- Processing ... ({d}%) ---", end="\r")
        time.sleep(0.02)
    print(" \n")

# القوائم

numbers = []

# المتغيرات

x = 1
a = " "
note = "The overall average of the numbers you enter will be calculated."

# الترحيب

print("     --- --- --- --- ---")
print("    | Arithmetic average |".upper())
print("     --- --- --- --- ---\n")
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

download_animation()



"""عرض النتائج """


arithmetic_average = sum(numbers)/len(numbers)

print("¨¨"*10)
print(f"The arithmetic average of the input numbers is : \"{arithmetic_average:.2f}\"")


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

     
