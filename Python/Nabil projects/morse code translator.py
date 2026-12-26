# المكتبات

import time
import sys

# القواميس
morse_en = {
    "a": "*-", "b": "-***", "c": "-*-*", "d": "-**",
    "e": "*", "f": "**-*", "g": "--*", "h": "****",
    "i": "**", "j": "*---", "k": "-*-", "l": "*-**",
    "m": "--", "n": "-*", "o": "---", "p": "*--*",
    "q": "--*-", "r": "*-*", "s": "***", "t": "-",
    "u": "**-", "v": "***-", "w": "*--", "x": "-**-",
    "y": "-*--", "z": "--**"
}
morse_ar = {
    "ا": "*-", "ب": "-***", "ت": "-", "ث": "-*-*",
    "ج": "--*", "ح": "****", "خ": "-**-",
    "د": "-**", "ذ": "**--", "ر": "*-*",
    "ز": "---*", "س": "***", "ش": "----",
    "ص": "-*-.", "ض": "***-", "ط": "**-",
    "ظ": "-*--", "ع": "*--*", "غ": "--.",
    "ف": "**-*", "ق": "--*-", "ك": "-*-",
    "ل": "*-**", "م": "--", "ن": "-*",
    "ه": "*", "و": "*--", "ي": "**",
    "ء": "*", "ئ": "*", "ؤ": "*", "ة": "***",
    "ى": "**", "إ": "*-", "أ": "*-"
}
symbols = {
    "0": "-----", "1": "*----", "2": "**---",
    "3": "***--", "4": "****-", "5": "*****",
    "6": "-****", "7": "--***", "8": "---**",
    "9": "----*",

    " ": " ",
    ".": "*-*-*-",
    ",": "--**--",
    "،": "--**--",
    ";": "-*-*-*",
    "؛": "-*-*-*",
    ":": "---***",
    "?": "**--**",
    "!": "-*-*--",
    "-": "-****-",
    "/": "-**-*",
    "(": "-*--*",
    ")": "-*--*-",
    '"': "*-**-*",
    "'": "*----*",
    "`": "*----*",
    "+": "*-*-*",
    "=": "-***-",
    "_": "**--*-",
    "$": "***-**-",
    "@": "*--*-*",
    "&": "*-***"
}

# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    for x in range(rep):
        print(f"{form}",end = "",flush=True)
        time.sleep(delay)
    print(" ")

""" دالة خاصة لعرض حدوث خطا """

def error(show_error):
    print("_"*15)
    print(show_error.upper())
    line("-",15,0.02)

""" دالة كتابة الجملة بمؤثرات بصرية"""

def animated_sentences(sentence,delay=0.05):
    for s in sentence:
        print(f"{s}",end = "",flush=True)
        time.sleep(delay)
    print(" ")


"""دالة شكر ووداع"""

def thanks():
    print("¨¨"*10)
    for b in "THANKS FOR USING OUR PROGRAM !!!":
        print(f"{b}",end = "",flush=True)
        time.sleep(0.05)
    print(" \n")
    sys.exit()


"""دالة لفحص رسالة المستخدم"""
def scan(text):
    x = 0
    on_1 = True
    on_2 = True
    for letter in text:
        if letter in morse_en and on_1 == True:
            x+=1
            on_1 = False
        elif letter in morse_ar and on_2 == True:
            x+=1
            on_2 = False
    return x

def scan2(text):
    on = True
    for letter in text:
        if (letter not in morse_en) and (letter not in morse_ar) and (letter not in symbols):
            on = False
    return on


"""دالة للتشفير """
def morse(text,delay=0.02):
    for letter in text:
        if letter in morse_en:
            print(morse_en[letter],end=" ",flush=True)
        elif letter in morse_ar:
            print(morse_ar[letter],end=" ",flush=True)
        elif letter == " ":
            print(" | ",end="",flush=True) 
            continue
        else:
            print(symbols[letter],end=" ",flush=True)
        time.sleep(delay)
    print(" ")
    time.sleep(1)



        
# المتغيرات

note = "Note:This program supports Arabic and English.enjoy ! "


# الترحيب

print("    --- --- --- --- --- --- --- ---")
print("   |    morse code translator     |".upper())
print("    --- --- --- --- --- --- --- ---\n")
line("_",20,0.05)

animated_sentences(note,0.02)
print("_"*20)


while True:
    message = input("Enter your message :\nor enter \"quit\" to exit : ").lower()
    if not message:
        error("You haven't written anything. Try again !")
        continue
    elif message == "quit":
        thanks()

    elif scan(message) == 2:
        error("The message must be entered in only one language.")
        continue

    elif scan2(message) == False:
        error("Your message include unsupported letters")
        continue

    line("~",20,0.05)
    animated_sentences("The message in Morse code is :")
    morse(message)
    line("~",20,0.05)


    


    









