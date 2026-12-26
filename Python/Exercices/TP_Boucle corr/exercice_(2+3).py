# hello world 


# المكتبات

import time

# الدوال 

"""  --- هذه هي الدالة التي منها سيتم حساب مجموع تكرارات الرقم الذي سيدخله المستخدم """

def rep(num,opp,result):
    full_calcul = ""
    for x in range(1,num+1):
        if x < num:
            calcul = f" {x} {opp}"
        elif x == num:
            calcul = f" {x} = "
        full_calcul+=calcul
        if opp == "+":
            result += x
        elif opp == "*":
            result *= x

    print(f"|{full_calcul}{result} |\n")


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


# الترحيب

print("     --- --- --- ---")
print("    | total numbers |".upper())
print("     --- --- --- ---\n")
line("_",20,0.05)

""" هنا سيدخل المستخدم رقم معين """

while True:
    user_num = input("enter any number : ".title()) ; print(" ")
    if not user_num:
        error()
        continue
    try:
        user_num = int(user_num)
    except ValueError:
        error()
        continue

    if user_num < 0:
        print("_"*15)
        print("please...enter a positive number !!".upper())
        line("-",15,0.02) 
        continue       

    break



line("-",20,0.05)

"""(هنا سيدخل المستخدم نوع التكرار الذي يريده (الجمع او الضرب """

while True:
    operation_type = input(" What type of repetition do you want ? \n\n 1.Collection process (+)\n" \
    " 2.Multiplication process (*)\n\n" \
    "choice here : ")
    if not operation_type:
        error()
        continue

#هنا سيتم تفعيل الدالة : total() 

    elif operation_type == "1":
        line("-",20,0.02)
        rep(user_num,"+",0)

#هنا سيتم تفعيل الدالة : multiplication()
        
    elif operation_type == "2":
        line("-",20,0.02)
        rep(user_num,"*",1)
    else:
        print("_"*20)
        print("please...enter \"1\" or \"2\"".upper())
        line("-",15,0.02)
        continue
    break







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

"""ملاحظة : تم اعتماد دالة total() multiplication() مراجعة درس الدوال في بايثون و تطبيق ما تعلمته في هذا التمرين . """


# good bye world !!!



# Nabil 








