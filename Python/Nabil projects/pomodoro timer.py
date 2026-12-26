import time


print("__________________")
print("     welcome".upper())
print("__________________\n")
print("pomodoro timer ".title())
print("-----------")
x = int(input("Enter time in minutes : ".title()))
y = x * 60

# print(f"{mins}:{secs}")
print("_______________________")
while y > 0:
    mins = y // 60
    mins = f"{mins:02d}"
    secs = y % 60
    secs = f"{secs:02d}"
    print(f"\r{mins}:{secs}", end="")
    y-=1
    time.sleep(1)

print("yooo !!!! its time to break bro !😂❤")   

