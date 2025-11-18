def game1(choice):
    import random   
    print("Welcome to Game Center 🤓")
    mychoice = int(input("Enter your number Between 1 - 100"))
    computer_choice = random.randint(1,100)
    if mychoice == computer_choice:
        print ("I won! 👓")
    else:
        if mychoice <= computer_choice:
            print ("You are a little bit close, try again")
        else:
            print("Very far than expected")
    print ("you loose! 😕. Computer choice is",computer_choice)


def game2(rps):
    import random
    choice = ['rock','paper','scissors']
    mychoice = input("enter your choice")
    computer = random.choice(choice)
    print(f"Computer choice is:{computer}")
    if mychoice == computer:
        print("it is tie")
    if ((mychoice == "scissors" and computer=="paper") or (mychoice == "rock" and computer=="paper") or (mychoice == "rock" and computer=="scissors")):
        print("you won")
    else:
        print("you loose")


def game3():
    pass