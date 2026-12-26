def error():
    print("-"*15)
    print("error...try again !".upper())
    print("-"*15)



while True:
    value = input("Enter a value : ")
    if not value:
        error()
        continue
    break

print("~"*20)


for x in range(1,11):
    while True:
        num = input(f"enter number {x} : ")
        if not num:
            error()
            continue
        try:
            num = float(num)
        except ValueError:
            error()
            continue
        break
    print("-"*15)


print("\nfin")

"""ملاحضة : لم افهم السؤال جيدا"""


# ꧁☬nabil☬꧂