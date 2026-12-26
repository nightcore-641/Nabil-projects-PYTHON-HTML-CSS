import nabil

list_u_letter = [chr(x) for x in range(65,91)]
list_l_letter = [chr(x) for x in range(97,123)]
list_numbers = [x for x in range(10)]
list_symbols = [chr(x) for x in range(33,65)]
all_content_lists = [list_u_letter,list_l_letter,list_numbers,list_symbols]

note = "Note : This program generates random passwords based on user request."

elements = {
    "Uppercase Letters" : None,
    "Lowercase Letters" : None,
    "Numbers" : None,
    "Symbols" : None
}



nabil.welcome("PASSWORD GENERATOR","-")
nabil.animated_sentences(note,0.02)
nabil.line("_",70,0.01) ; print(" ")

def password(pw_lines,components):
    user_elements = []
    user_password = ""

    for x in range(len(components)):
        if components[x] == True:
            user_elements.append(all_content_lists[x])
    if not user_elements:
        user_password = "Nothing :)"
    else:
        for i in range(pw_lines):
            random_element_list = nabil.random.choice(user_elements)
            random_characters = nabil.random.choice(random_element_list)
            user_password+=str(random_characters)

    return user_password
        


while nabil.run:
    line = input("How many lines do you want in your password? : ").strip()
    if not line:
        nabil.error("You didn't enter anything...try again")
        continue
    try:
        line = int(line)
    except ValueError:
        nabil.error("Enter a valid number")
        continue
    if line <= 0:
        nabil.error("Enter a positive number")
        continue

    nabil.line("-",20,0.02)

    for n in elements:
        while True:
            elements[n] = input(f"Do you want it to contain {n}? (y/n) : ").lower().strip()
            if (not elements[n]) or (elements[n] not in ["y","n"]):
                nabil.error("Please choose one of the two options")
                continue
            if elements[n] == "y":
                elements[n] = True
            else:
                elements[n] = False
            break
        nabil.line("-",20,0.02)
        
    nabil.download()
    nabil.animated_sentences("Your password :")
    nabil.line("_",20,0.02)
    user_password = password(line,[elements["Uppercase Letters"],
                                            elements["Lowercase Letters"],
                                            elements["Numbers"],
                                            elements["Symbols"]])
    nabil.animated_sentences(user_password,0.02)
    nabil.pyperclip.copy(user_password)
    nabil.line("_",20,0.02)
    while True:
        user_restart = input("do you want to restart again ?\n\n - enter \"y\" to restart\n - enter anything else to exit\n\nenter here : ").lower().strip()
        if not user_restart:
            nabil.error("please...Choose one of the two options")
            continue
        if user_restart == "y":
            print("_"*20)
            print("Restarting...")
            nabil.line("_",20,0.05)
            nabil.os.system("cls")
            nabil.welcome("PASSWORD GENERATOR","-")
            break
        else:
            nabil.run=False
            break

nabil.thanks()


#Nabil




