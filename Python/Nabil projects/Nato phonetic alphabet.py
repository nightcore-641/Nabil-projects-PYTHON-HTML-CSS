import time




def line(opp,rep,delay):
    for l in range(rep):
        print(f"{opp}",end = "",flush=True)
        time.sleep(delay)
    print(" ")

def error(type_error):
    print("-"*20)
    print(type_error.upper())
    line("-",20,0.05)

npa = {
    'A': 'Alfa', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta', 'E': 'Echo',
    'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel', 'I': 'India', 'J': 'Juliett',
    'K': 'Kilo', 'L': 'Lima', 'M': 'Mike', 'N': 'November', 'O': 'Oscar',
    'P': 'Papa', 'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray', 'Y': 'Yanke',
    'Z': 'Zulu'
}




print("="*22)
print("NATO PHONETIC ALPHABET")
line("=",22,0.05)



while True:
    name = input("Please enter your name : ").upper()
    if not name:
        error("error...try again !")
        continue
    break
line("~",20,0.05)
print("the spilling of your phonetically is :")
for x in name:
    if x in npa:
        y = f"{x} : {npa[x]}"
    elif x == " ":
        y = "-"*4
    else:
        y = f"{x} : {x}"
    print(y)
time.sleep(1)
line("~",20,0.05)






