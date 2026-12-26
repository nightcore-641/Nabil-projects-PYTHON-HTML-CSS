# المكتبات

from nabil import *

# القواميس

contact_dictionary = {}

# المتغيرات

note = "Note: This is a program that allows you to add numbers, view them and delete them whenever you want, enjoy"

# الترحيب

print("    --- --- --- --- --- ")
print("   |    contact book    |".upper())
print("    --- --- --- --- --- \n")
line("_",20,0.05)

animated_sentences(note,0.02)
print("_"*20)  

"""عرض خيارات البرنامج للمستخدم"""


while True:
    choose = input("what do you want ?\n1.Add\n2.view\n3.delete\n4.exit\nchoose here : ")
    if (not choose ) or (choose not in ["1","2","3","4"]):
        error("Please..choose one of the two options !")
        continue

    line("_",20,0.02)
    if choose == "1":
        while True:
            name = input("Enter the name : ").lower()
            if not name:
                error("You haven't written anything. Try again !")
                continue
            break
        line("_",20,0.02)
        while True:
            start = False
            num = input(f"Enter {name.title()}'s phone number : ")
            if not num:
                error("Please..choose one of the two options !")
                continue
            if num[0] == "+":
                start = True
            try :
                num = int(num)
            except ValueError:
                error("please...enter the phone number !")
                continue
            if start == True:
                num = f"{num:+d}"
            break

        line("~",20,0.05)
        contact_dictionary[name] = num
        animated_sentences("---- Added ---")
        line("~",20,0.05)
        os.system("cls")
        continue

    elif choose == "2":
        if not contact_dictionary:
            error("there is no contact in the list !")
            continue

        animated_sentences("your contact list is :")
        line("~",20,0.05)
        y = 1
        for x in contact_dictionary:
            print(f"{y:02d}) {x.title()} : {contact_dictionary[x]}")
            y+=1
            time.sleep(0.05)
        time.sleep(1)
        line("~",20,0.05)
        continue

    elif choose == "3":
        if not contact_dictionary:
            error("there is no contact in the list !")
            continue
        animated_sentences("your contact list is :")
        y = 1
        for x in contact_dictionary:
            print(f"{y:02d}) {x} : {contact_dictionary[x]}")
            y+=1
            time.sleep(0.05)
        print("_"*20)
        run = True
        while run:
            delete = input("Enter the name of the contact you want to delete : ").lower()
            if (not delete) or (delete not in contact_dictionary):
                n = 0
                d_contact = None
                while len(delete)>n:
                    for contact in contact_dictionary:
                        if contact[n] == delete[n]:
                            d_contact = contact
                            n += len(delete) ** 2
                            break
                        n+=1
                
                error("You did not enter any contacts from the list.")
                if d_contact != None:
                    while True:
                        d_choose = input(f"did you mean \"{d_contact}\" ? (y/n) : ").lower()
                        if not d_choose or d_choose not in ["y","n"]:
                            error("please...choose one of the two options !")
                            continue
                        print("-"*10)
                        if d_choose == "n":
                            animated_sentences("ok...restarting...")
                            line("_",20,0.05)
                            run = False
                            os.system("cls")
                            break
                        else:
                            contact_dictionary.pop(d_contact)
                            animated_sentences("---- Deleted ---")
                            line("~",20,0.05)
                            run = False
                            os.system("cls")
                            break

            else:
                contact_dictionary.pop(delete)
                print("-"*10)
                animated_sentences("---- Deleted ---")
                line("~",20,0.05)
                os.system("cls")
                break

    else:
        thanks()




        
        



            








        
















