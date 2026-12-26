# المكتبات

import time
import sys
import os

# الدوال 

""" دالة خاصة بالموثرات البصرية """

def line(form,rep,delay):
    for x in range(rep):
        print(f"{form}",end = "",flush=True)
        time.sleep(delay)
    print(" ")

""" دالة خاصة لعرض حدوث خطا """

def error(show_error):
    print(" ")
    print("-"*15)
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
# القواميس 

coc = {'tirane': 'albania', 'algiers': 'algeria', 'andorra la vella': 'andorra', 'luanda': 'angola',
 'saint johns': 'antigua and barbuda', 'buenos aires': 'argentina', 'yerevan': 'armenia',
 'canberra': 'australia', 'vienna': 'austria', 'baku': 'azerbaijan', 'nassau': 'bahamas',
 'manama': 'bahrain', 'dhaka': 'bangladesh', 'bridgetown': 'barbados', 'minsk': 'belarus',
 'brussels': 'belgium', 'belmopan': 'belize', 'porto novo': 'benin', 'thimphu': 'bhutan',
 'la paz': 'bolivia', 'sarajevo': 'bosnia and herzegovina', 'gaborone': 'botswana',
 'brasilia': 'brazil', 'bandar seri begawan': 'brunei', 'sofia': 'bulgaria',
 'ouagadougou': 'burkina faso', 'gitega': 'burundi', 'phnom penh': 'cambodia', 'yaounde': 'cameroon',
 'ottawa': 'canada', 'praia': 'cape verde', 'bangui': 'central african republic', 'ndjamena': 'chad',
 'santiago': 'chile', 'beijing': 'china', 'bogota': 'colombia', 'moroni': 'comoros',
 'kinshasa': 'congo, democratic republic of the', 'brazzaville': 'congo, republic of the',
 'san jose': 'costa rica', 'yamoussoukro': 'côte d ivoire (ivory coast)', 'zagreb': 'croatia',
 'havana': 'cuba', 'nicosia': 'cyprus', 'prague': 'czech republic (czechia)',
 'copenhagen': 'denmark', 'djibouti': 'djibouti', 'roseau': 'dominica',
 'santo domingo': 'dominican republic', 'dili': 'east timor', 'quito': 'ecuador', 'cairo': 'egypt',
 'san salvador': 'el salvador', 'london': 'england', 'malabo': 'equatorial guinea',
 'asmara': 'eritrea', 'tallinn': 'estonia', 'mbabana': 'eswatini (swaziland)',
 'addis ababa': 'ethiopia', 'palikir': 'federated states of micronesia', 'suva': 'fiji',
 'helsinki': 'finland', 'paris': 'france', 'libreville': 'gabon', 'banjul': 'gambia',
 'tbilisi': 'georgia', 'berlin': 'germany', 'accra': 'ghana', 'athens': 'greece',
 'saint georges': 'grenada', 'guatemala': 'guatemala', 'conakry': 'guinea',
 'bissau': 'guinea-bissau', 'georgetown': 'guyana', 'port au prince': 'haiti',
 'tegucigalpa': 'honduras', 'budapest': 'hungary', 'reykjavik': 'iceland', 'new delhi': 'india',
 'jakarta': 'indonesia', 'tehran': 'iran', 'baghdad': 'iraq', 'dublin': 'ireland',
 'jerusalem': 'palastine', 'rome': 'italy', 'kingston': 'jamaica', 'tokyo': 'japan',
 'amman': 'jordan', 'nur sultan': 'kazakhstan', 'nairobi': 'kenya', 'tarawa atoll': 'kiribati',
 'pristina': 'kosovo', 'kuwait': 'kuwait', 'bishkek': 'kyrgyzstan', 'vientiane': 'laos',
 'riga': 'latvia', 'beirut': 'lebanon', 'maseru': 'lesotho', 'monrovia': 'liberia',
 'tripoli': 'libya', 'vaduz': 'liechtenstein', 'vilnius': 'lithuania', 'luxembourg': 'luxembourg',
 'antananarivo': 'madagascar', 'lilongwe': 'malawi', 'kuala lumpur': 'malaysia', 'male': 'maldives',
 'bamako': 'mali', 'valletta': 'malta', 'majuro': 'marshall islands', 'nouakchott': 'mauritania',
 'port louis': 'mauritius', 'mexico': 'mexico', 'chisinau': 'moldova', 'monaco': 'monaco',
 'ulaanbaatar': 'mongolia', 'podgorica': 'montenegro', 'rabat': 'morocco', 'maputo': 'mozambique',
 'nay pyi taw': 'myanmar (burma)', 'windhoek': 'namibia', 'kathmandu': 'nepal',
 'amsterdam': 'netherlands', 'wellington': 'new zealand', 'managua': 'nicaragua', 'niamey': 'niger',
 'abuja': 'nigeria', 'pyongyang': 'north korea', 'skopje': 'north macedonia (macedonia)',
 'belfast': 'northern ireland', 'oslo': 'norway', 'muscat': 'oman', 'islamabad': 'pakistan',
 'melekeok': 'palau', 'panama': 'panama', 'port moresby': 'papua new guinea', 'asuncion': 'paraguay',
 'lima': 'peru', 'manila': 'philippines', 'warsaw': 'poland', 'lisbon': 'portugal', 'doha': 'qatar',
 'bucharest': 'romania', 'moscow': 'russia', 'kigali': 'rwanda',
 'basseterre': 'saint kitts and nevis', 'castries': 'saint lucia',
 'kingstown': 'saint vincent and the grenadines', 'apia': 'samoa', 'san marino': 'san marino',
 'sao tome': 'sao tome and principe', 'riyadh': 'saudi arabia', 'edinburgh': 'scotland',
 'dakar': 'senegal', 'belgrade': 'serbia', 'victoria': 'seychelles', 'freetown': 'sierra leone',
 'singapore': 'singapore', 'bratislava': 'slovakia', 'ljubljana': 'slovenia',
 'honiara': 'solomon islands', 'mogadishu': 'somalia', 'seoul': 'south korea', 'juba': 'south sudan',
 'madrid': 'spain', 'pretoria': 'south africa', 'sri jayawardenapura kotte': 'sri lanka',
 'khartoum': 'sudan', 'paramaribo': 'suriname', 'stockholm': 'sweden', 'bern': 'switzerland',
 'damascus': 'syria', 'taipei': 'taiwan', 'dushanbe': 'tajikistan', 'dodoma': 'tanzania',
 'bangkok': 'thailand', 'lome': 'togo', 'nukualofa': 'tonga', 'tunis': 'tunisia',
 'ankara': 'türkiye (turkey)', 'ashgabat': 'turkmenistan', 'funafuti': 'tuvalu', 'kampala': 'uganda',
 'kyiv': 'ukraine', 'abu dhabi': 'united arab emirates', 'washington': 'united states',
 'montevideo': 'uruguay', 'tashkent': 'uzbekistan', 'port vila': 'vanuatu',
 'vatican': 'vatican city', 'caracas': 'venezuela', 'hanoi': 'vietnam', 'cardiff': 'wales',
 'sanaa': 'yemen', 'lusaka': 'zambia', 'harare': 'zimbabwe'}


# المتغيرات
running_loop_1 = True

note = "Challenge yourself to know the capitals of the world's countries"


# الترحيب
os.system("cls")
print("   --- --- --- --- --- --- --- --- ---")
print("   |    ☆彡𝑾𝒐𝒓𝒍𝒅 𝑪𝒂𝒑𝒊𝒕𝒂𝒍𝒔 𝑮𝒂𝒎𝒆彡☆    |".upper())
print("   --- --- --- --- --- --- --- --- ---\n")
line("_",30,0.05)
animated_sentences(note,0.02)
print("_"*30)

# ادخال المستخدم العاصمة الاولى

while running_loop_1:
    capital = input("\nPlease enter any capital in the world : ").lower()
    if not capital:
        error("You haven't written anything. Try again !")
        continue
    if capital not in coc:
        error(f"\"{capital}\" is not a capital")
        continue

    line("_",20,0.02)
    
    animated_sentences(f"Correct ! \"{capital}\" in the capital of \"{coc[capital]}\"")
    score = 1

    print("_"*20)
    running_loop_2 = True

# ادخال المستخدم العاصمة التالية مع عرض النتائج

    while running_loop_2:
        next_capital = input(f"What is the capital in the world start with \"{capital[-1]}\" letter ? : ").lower()
        if not next_capital:
            error("You haven't written anything. Try again !")
            continue

        if next_capital[0] != capital[-1]:
            error("The next capital city's name must start with\nthe last letter of the previous capital city")
            continue
        if next_capital in coc:

            line("_",20,0.02)
            capital = next_capital

            animated_sentences(f"Correct ! \"{next_capital}\" in the capital of \"{coc[next_capital]}\"")
            score+=1
            print("_"*20)
            continue


        else:
            line("_",20,0.02)
            animated_sentences(f"Wrong! \"{next_capital}\" is not correct.")
            for c in coc:
                if c[0] == next_capital[0]:
                    correct_capital = c
                    correct_country = coc[c]
            if correct_capital:
                animated_sentences(f"you can say \"{correct_capital}\" the capital of \"{correct_country}\"")
            animated_sentences(f"your score is {score}")

        time.sleep(1)
        line("~",20,0.05)

        # الاعادة او الخروج 
        
        while True:
            user_restart = input("do you want to restart again ?\n\n - enter \"y\" to restart\n - enter anything else to exit\n\nenter here : ").lower()
            if not user_restart:
                error("please...Choose one of the two options")
                continue
            if user_restart == "y":
                print("_"*20)
                print("Restarting...")
                line("_",20,0.05)
                os.system("cls")
                running_loop_2 = False
                break
            else:
                running_loop_2 = False
                running_loop_1 = False
                break

thanks()

             

