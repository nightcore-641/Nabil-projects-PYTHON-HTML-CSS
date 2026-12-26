import nabil
nabil.os.system("cls")
xo = False

values = [x for x in range(1,10)]

nabil.animated_sentences(f""" 
                                |       |
                             {values[0]}  |   {values[1]}   |   {values[2]}
                        __________________________
                                |       |
                             {values[3]}  |   {values[4]}   |   {values[5]}
                        __________________________
                                |       |
                             {values[6]}  |   {values[7]}   |   {values[8]}

""",0.003)

while True:
    game = (f""" 
                                |       |
                             {values[0]}  |   {values[1]}   |   {values[2]}
                        __________________________
                                |       |
                             {values[3]}  |   {values[4]}   |   {values[5]}
                        __________________________
                                |       |
                             {values[6]}  |   {values[7]}   |   {values[8]}

""")
    if xo == True:
        nabil.os.system("cls")
        print(game)
    game_over = False
    xo = True

    if (values[0:3] == ["X" for x in range(3)]) or (values[3:6] == ["X" for x in range(3)]) or (values[6:9] == ["X" for x in range(3)]) or (values[0:7:3] == ["X" for x in range(3)]) or (values[1:8:3] == ["X" for x in range(3)]) or (values[2:9:3] == ["X" for x in range(3)]) or (values[0:9:4] == ["X" for x in range(3)]) or (values[2:7:2] == ["X" for x in range(3)]):
        winer = '~~~ YOU WIN ! ~~~'
        game_over = True

    elif (values[0:3] == ["O" for x in range(3)]) or (values[3:6] == ["O" for x in range(3)]) or (values[6:9] == ["O" for x in range(3)]) or (values[0:7:3] == ["O" for x in range(3)]) or (values[1:8:3] == ["O" for x in range(3)]) or (values[2:9:3] == ["O" for x in range(3)]) or (values[0:9:4] == ["O" for x in range(3)]) or (values[2:7:2] == ["O" for x in range(3)]):
        winer ='~~~ YOU LOSE ! ~~~'
        game_over = True

    if game_over == True:
        while True:
            restart = input(f"{winer}\nrestart ? (y/n) : ").strip().lower()
            if not restart or restart not in ["y","n"]:
                print(" --- try again ! ---")
                nabil.time.sleep(0.2)
                nabil.os.system("cls")
                print(game)
                continue
                
            if restart == "y":
                values = [x for x in range(1,10)]
                nabil.download()
                break
            else:
                print(" ")
                nabil.thanks()


    auto_restart = True
    for i in values:
        if i in range(1,10):
            auto_restart = False
    if auto_restart == True:
        print('~~~ DRAW ! ~~~')
        values = [x for x in range(1,10)]
        nabil.download()



    
    if auto_restart == False and game_over==False:
        choose = input("Enter the number : ").strip()
        if not choose:
            pass
        try:
            choose = int(choose)
        except ValueError:
            pass
        if choose not in values:
            pass

        else:
            values[(choose-1)] = "X"
            print(" --- DONE ! ---")
            nabil.time.sleep(0.2)
            
            run_boot = False
            for i in values:
                if i in range(1,10):
                    run_boot = True
            while run_boot:
                boot_choice = nabil.random.choice(values)
                if boot_choice in range(1,10):
                    break
            if boot_choice:
                values[(boot_choice-1)] = "O"
            continue

        print(" --- try again ! ---")
        nabil.time.sleep(0.2)

        
        
#Nabil


