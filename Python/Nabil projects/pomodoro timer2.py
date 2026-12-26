# user > hour / mins / secs : timeline ..
# Libraries
import time
import random
# Welcome
print("       --- --- --- ---")
print("      ---  welcome  ---".upper())
print("       --- --- --- ---\n")
print("_____________________________")
minus = "-"
underscore = "_"
clock = ["Time is up", "the clock has struck", "The set time has passed", "Out of time"]
time.sleep(0.5)
print("pomodoro time".title())
# x = hours / y = minutes / z = seconds
while True:
    print("_____________________________\n")
    x = int(input("enter the hours : "))
    if (x < 0 or x > 59 ):
        print("-----------------")
        print("The number of hours, minutes, or seconds must be between \"0 and 59\" !!!".upper())
        print("-----------------")
        continue
    elif (0<= x <=59):
        for a in range(20):
            print(f"\r{minus}",end = " ")
            time.sleep(0.05)
            minus+="-"
        print("") 
        minus = "-"
    else:
        print("-----------------")
        print("error !!!  try again".upper())
        print("-----------------")
        continue
    y = int(input("enter the minutes : "))
    if ( y < 0 or y > 59 ):
        print("-----------------")
        print("The number of hours, minutes, or seconds must be between \"0 and 59\" !!!".upper())
        print("-----------------")
        continue
    elif (0<= y <= 59):
        for a in range(20):
            print(f"\r{minus}",end = " ")
            time.sleep(0.05)
            minus+="-"
        print("")
        minus = "-"
    else:
        print("-----------------")
        print("error !!!  try again".upper())
        print("-----------------")
        continue       
    z = int(input("enter the seconds : "))
    if ( z < 0 or z > 59 ):
        print("-----------------")
        print("The number of hours, minutes, or seconds must be between \"0 and 59\" !!!".upper())
        print("-----------------")
        continue
    elif (0<= z <= 59):
        for b in range (29):
            print(f"{underscore}",end = "\r")
            underscore+="_"
            time.sleep(0.05)
        print("")
        underscore = "_"
    else:
        print("-----------------")
        print("error !!!  try again".upper())
        print("-----------------")
        continue
    
# time :
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    while (0<= x <=59) and (0<= y <= 59) and (0<= z <= 59):
        if z > 0:
            print(f"      {x:02d}:{y:02d}:{z:02d}",end = "\r")
            z-=1
            time.sleep(1)
        elif x == 0 and y == 0 and z == 0:   
            break
        
        elif z == 0 and y == 0:
            x-=1
            y+=59
            z+=59
            continue
        elif z == 0:
            z+=59
            y-=1
            continue
# time out
    user_time_out = (random.choice(clock))
    print("***************************")
    print(f"{user_time_out}".upper())
    print("***************************")
# restart
    user_restart = input("do you want to restart again ?\n\nWrite \"1\" to repeat\nor\nWrite anything else to refuse the return\n\nchoice : ".title()).lower()
    print("_____________________________")
    if user_restart == "1":
        print("ok...Replay is in progress".title())
        for a in range(20):
            print(f"\r{minus}",end = " ")
            time.sleep(0.05)
            minus+="-"
        print("") 
        minus = "-"
        continue
    else:
        print("--------------------------------------")
        print("ok...thanks for using our programm !!!")
        print("--------------------------------------")
        break


