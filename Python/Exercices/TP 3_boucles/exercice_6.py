# hello world 


# المكتبات

import time
import sys


# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    for x in range(rep):
        print(f"{form}",end = "",flush=True)
        time.sleep(delay)
    print(" \n")


"""دالة شكر ووداع"""

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()




# الترحيب

print("    --- --- --- --- --- --- ---")
print("   |    𝐌𝐮𝐥𝐭𝐢𝐩𝐥𝐢𝐜𝐚𝐭𝐢𝐨𝐧 𝐭𝐚𝐛𝐥𝐞    |".upper())
print("    --- --- --- --- --- --- ---\n")
line("_",20,0.05)


b = "X*Y|  "
for a in range(11):
    print(f"{b}{a:02d}",end = " ")
    b = ""

print("\n","-"*38,sep="")

for x in range(11):
    z = f"{x:02d} |  "
    for y in range(11):
        print(f"{z}{(x*y):02d}",end = " ")
        time.sleep(0.02)
        z = ""
    print("\n")

line("~",20,0.05)

thanks()









