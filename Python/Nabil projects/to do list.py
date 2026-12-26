
# welcome
print("       --- --- --- ---")
print("      ---  welcome  ---".upper())
print("       --- --- --- ---\n")
print("_____________________________")
print("  to-do list app !".title())
print("_____________________________\n")
# variables
minus = "-"
underscore = "_"
task_numbers = 1
b = " "
good_bye = "good bye "
pease_out = "pease out"
see_you_later = "see you later "
# list
user_tasks = []
bye = [good_bye, pease_out, see_you_later]
# Libraries
import time
import random

while True:
    print("choose an option :\n1. add task\n2. view tasks\n3. delete task\n4. exit\n".title())
    choice = input("enter your choice (1-4) : ".title())
    if choice == "1":
        for x in range(20):
            print(f"\r{minus}",end = " ")
            minus+="-"
            time.sleep(0.05)
        print(" ")
        minus = "-"
        task = input("enter the task : ".title())
        if not task:
            print("________________")
            print("  You didn't write anything in the \"Add Task\" field.")
            for y in range(20):
                print(f"{underscore}",end = "\r")
                underscore+="_"
                time.sleep(0.05)
            print(" ")
            underscore = "_"
            print(" ")
            continue


        for x in range(20):
            print(f"\r{minus}",end = " ")
            minus+="-"
            time.sleep(0.05)
        print(" ")
        minus = "-" 
        user_tasks.append(task)
        print("task added".title())
        for y in range(30):
            print(f"\r {underscore}", end = " ")
            underscore+="_"
            time.sleep(0.05)
        print(" \n")
        underscore = "_"
    elif choice == "2":
        for x in range(20):
            print(f"\r{minus}",end = " ")
            minus+="-"
            time.sleep(0.05)
        print(" ")
        minus = "-"
        if not user_tasks:
            print("   No tasks have been added ".title())
            for y in range(20):
                print(f"{underscore}",end = "\r")
                underscore+="_"
                time.sleep(0.05)
            print(" ")
            underscore = "_"
            print(" ")
            continue
        print("your tasks :\n".title())
        for z in user_tasks:
            print(f"{task_numbers}. {z}")
            task_numbers+=1
        task_numbers = 1
        time.sleep(2)
        for y in range(30):
            print(f"\r {underscore}", end = " ")
            underscore+="_"
            time.sleep(0.05)
        print(" \n")
        underscore = "_"
    elif choice == "3":
        for x in range(20):
            print(f"\r{minus}",end = " ")
            minus+="-"
            time.sleep(0.05)
        print(" ")
        minus = "-"
        if not user_tasks:
            print("   No tasks have been added ".title())
            for y in range(20):
                print(f"{underscore}",end = "\r")
                underscore+="_"
                time.sleep(0.05)
            print(" ")
            underscore = "_"
            print(" ")
            continue
        print("your tasks :\n".title())
        for z in user_tasks:
            print(f"{task_numbers}. {z}")
            task_numbers+=1
        task_numbers = 1
        print("\n________________")
        task_delete = int(input("enter task number to delete : ".title()))
        l = len(user_tasks)
        if task_delete <= l:
            for x in range(20):
                print(f"\r{minus}",end = " ")
                minus+="-"
                time.sleep(0.05)
            print(" ")
            minus = "-"
            task_deleted_number = task_delete - 1
            task_deleted = user_tasks[(task_deleted_number)]
            user_tasks.pop(task_deleted_number)
            print(f"deleted : \"{task_deleted}\" ")
            time.sleep(1)
            for y in range(30):
                print(f"\r {underscore}", end = " ")
                underscore+="_"
                time.sleep(0.05)
            print(" \n")
            underscore = "_"
            print(" ")
        if task_delete > l:
            print("   Select the task number from your task list ".title())
            for y in range(20):
                print(f"{underscore}",end = "\r")
                underscore+="_"
                time.sleep(0.05)
            print(" ")
            underscore = "_"
            print(" ")
            continue

    elif choice == "4":
        for x in range(20):
            print(f"\r{minus}",end = " ")
            minus+="-"
            time.sleep(0.05)
        print(" ")
        minus = "-"
        bye_random = random.choice(bye)
        if bye_random != pease_out:
            for a in bye_random:
                print(f"\r{b}",end = " ")
                time.sleep(0.5)
                b += a
            print(" ")
        elif bye_random == pease_out:
            for a in bye_random:
                print(f"{b}", end = "\r")
                b+=a
                time.sleep(0.05)
            print(" ")


        for y in range(30):
            print(f"\r {underscore}", end = " ")
            underscore+="_"
            time.sleep(0.05)
        print(" \n")
        underscore = "_"
        break
    elif choice == "":
        print("________________________________\n")
        print("error...try again !!!!".upper())
        print(" ")
        for y in range(30):
            print(f"\r {underscore}", end = " ")
            underscore+="_"
            time.sleep(0.05)
        print(" \n")
        underscore = "_"
        continue

    else:
        print("________________________________\n")
        print("error...try again !!!!".upper())
        print(" ")
        for y in range(30):
            print(f"\r {underscore}", end = " ")
            underscore+="_"
            time.sleep(0.05)
        print(" \n")
        underscore = "_"
        continue




        











