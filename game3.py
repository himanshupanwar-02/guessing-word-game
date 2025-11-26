import random

easy = ["cat","dog","rat","word","fine","next","life","game"]
medium = ["animals","collage","welcome","instagram","space","random"]
hard = ["python","developer","algorithm","function","module","percentage"]

def play_game():
    print("Welcome to the game")
    print("choose difficulty(easy,medium,hard) or exit")

#for chossing the defficulty
    entry = input("Enter the choise :").lower()

    if entry == "exit":
        return True
    
    if entry == "easy":
        word = random.choice(easy)
    
    elif entry == "medium":
        word = random.choice(medium)
    
    elif entry == "hard":
        word = random.choice(hard)

    else:
        print("Invalid emtry , try easy")
        word = random.choice(easy) 

    print("Now its time to guess thr word...")
    att = 0

    #game loop

    while True:
        guess = input("Entry your guess :").lower() 

        if guess == "exit":
            print("Thankyou ,better luck next time...")
            break

        att += 1

        if guess == word:
            print("congratulation , your gussed the word in",att, "attampt")
            print("great..!")
            break
        # for giving hint we are using strying to print

        hint = ""

        for i in range(len(word)):
            if guess [i] == word[i]:
                hint += guess[i] 
            
            else:
                hint += "_"

        print("your are almost close", hint)
    print("Game over")
    return False


name = input("Enter your name :")
while True:
    game = play_game()

    if game :
        break

    a = input("Hey do you want to play game(yes/no):")
     
    if a == "no":
        print("Thankyou , Goodbye")
        break