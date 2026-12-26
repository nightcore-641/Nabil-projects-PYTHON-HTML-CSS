from tools import *
welcome()
line("_",20,0.05)
animated_sentences(note,0.02)
print("_"*20)


while True:
    
    word = input(f"What is the meaning of ({(info())[0]}) in arabic? : ")
    if not word:
        error("You haven't written anything. Try again !")
        continue
    if word == "n":
        if attemps>0:
            animated_sentences(f"the answer is : {(info()[1])}")
            attemps-=1
            animated_sentences(f"Number of remaining attempts : {attemps}")
            cut()
        else:
            animated_sentences("Sorry, the number of attempts has expired.",0.02)
        line("-",10,0.02)
        continue

    if word == "q":
        print("-"*20)
        animated_sentences(f"your score is {score}")
        thanks() 

    if word != (info()[1]):
        error("Wrong! try again !")
        continue

    score+=1
    line("-",10,0.02)

    print("~"*20)
    animated_sentences(f"Correct,you have memorized {score} words")
    cut()
    line("~",20,0.02)
    if score == 10:
        animated_sentences(f"Great,you Have memorized {score} words,GOOD JOB !")
        thanks()
    continue
















