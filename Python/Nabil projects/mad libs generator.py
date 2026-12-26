from nabil import *
letters = [chr(x) for x in range(97,123)] + [chr(y) for y in range(65,91)] + [" "]

welcome("Profile","-")
line("_",20,0.05)
while True:
    name = input("enter your name : ").strip().capitalize()
    if not name:
        error("you haven't writen enything")
        continue
    for letter in name:
        if letter not in letters:
            error("Please do not use symbols.")
            break
    else:
        break
line("-",10,0.02)
while True:
    age = input("enter your age : ").strip().capitalize()
    if not age:
        error("you haven't writen enything")
        continue
    try:
        age = int(age)
    except ValueError:
        error("please...enter the age (integer number)")
        continue
    if age <= 0:
        error("please...enter the age (positive number)")
        continue
    break
line("-",10,0.02)
while True:
    job = input("what's your job? : ").strip().capitalize()
    if not job:
        error("you haven't writen enything")
        continue
    for letter in job:
        if letter not in letters:
            error("Please do not use symbols.")
            break
    else:
        break
line("-",10,0.02)
while True:
    hobby = input("what's your hobby? : ").strip().capitalize()
    if not hobby:
        error("you haven't writen enything")
        continue
    for letter in hobby:
        if letter not in letters:
            error("Please do not use symbols.")
            break
    else:
        break
line("-",10,0.02)
while True:
    file_name = input("enter the file name : ").strip().capitalize()
    if not file_name:
        error("you haven't writen enything")
        continue
    for letter in file_name:
        if letter not in letters:
            error("Please do not use symbols.")
            break
    else:
        break

line("_",20,0.05)
download()


profile = f"""            --- Personal Introduction Text ---

Peace, mercy, and blessings of God be upon you. It is a great honor to be with you today and to share this brief glimpse into who I am.
My name is {name.title()}. I am {age} years old. On a professional level, I currently work in the field of {job.title()}.
I chose this path out of passion and a desire to leave a positive impact while continuously developing my skills.
Throughout my journey, I have learned that success does not happen by chance; rather, it is the result of daily commitment and a constant drive to learn and acquire new experiences.
Alongside my professional life, I believe in the importance of maintaining a healthy work-life balance to renew my energy and stimulate creativity.
Therefore, I dedicate part of my free time to practicing my favorite hobby, which is {hobby.title()}. This hobby is not just a way to unwind;
it is a special space that helps me focus, think innovatively, and develop patience and self-discipline—qualities that reflect positively on all aspects of my life.
I am an ambitious person, open to new ideas, and I truly enjoy teamwork and exchanging expertise with others.
I always look forward to building fruitful professional and personal relationships, and I strive to be a qualitative asset to any environment I am a part of.
Thank you very much for your kind attention and your valuable time. I am delighted to meet you all, and I look forward to answering any questions or chatting further with you.
Thank you."""

try:
    user_path = os.path.expanduser("~")
    user_direcory = os.path.join(user_path,"desktop")
    with open(fr"{user_direcory}\{file_name}.txt","w",encoding="utf-8") as file:
        file.write(profile)
except PermissionError:
    error("sorry we have error")
    thanks()

animated_sentences("--- DONE ---")
thanks()
    
    



















