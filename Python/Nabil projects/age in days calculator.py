# days month hours

print("_________________________")
print("        welocme".upper())
print("_________________________\n")
print("--- age in days/months/hours calculator ---\n".title())
while True:
    age = int(input("enter your age : "))
    if age > 0 :
        days = age*365
        months = age*12
        hours = age * 8760
        print("---------------------------------")
        print(f"your age in days is : {days} days")
        print("~~~~~~~~")
        print(f"your age in months is : {months} months")
        print("~~~~~~~~")
        print(f"your age in hours is : {hours} hours")
        print("---------------------------------")
    elif age <= 0:
        print("---------------------------------")
        print("Age must be positive ! ".title())
        print("---------------------------------")

    user_restart = input("do you want to restat again (y/n) : ".title()).lower()
    if user_restart == "y":
        print("-----")
        print("Replay is in progress ...".title())
        print("-----")
        continue
    elif user_restart == "n":
        print("-----")
        print("ok...thanks for using our programm")
        print("-----")
        break
    else:
        print(f"please enter \"y\" or \"n\" not \"{user_restart}\"".upper())
        break
        




    













