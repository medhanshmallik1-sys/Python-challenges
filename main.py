import random
import time
number = random.randint(1,100)
def intro():
    print("May I ask you for your name?")
    global name  
    name = input()
    print(name + ",We are going to play a game. I am thinking of anumber between 1 and 100")
    if(number%2==0):
        x ='even'
    else:
        x ='odd'
    print("\nThis is an {} number". format(x))
    time.sleep(.5)
    print("Go, ahead. Guess!")
def pick():
    guessTaken = 0
    while guessTaken < 6:
        time.sleep(.25)
        enter = input("Guess: ")
        try:
            guess = int(enter)
            if guess<=100 and guess>=1:
                guessTaken = guessTaken + 1
                if guessTaken<6:
                    if guess<number:
                        print("Your guess is too low. ")
                    if guess>number:
                        print("Your guess is too high. ")
                    if guess!=number:
                        print("Try again.")    
                    if guess==number:
                        break
            if guess>100 or guess<1:
                print("Silly Goose! That isn't in the range!")
        except:
            print("I dont think that "+ enter + " is a number. Try again.")
    if guess==number:    
        guessTaken = str(guessTaken)
        print('Good job, {}! you gussed my number in{} guesses! ' .format(name, guessTaken))
    if guess!=number:
        print("Nope. the number was" + str(number))
playAgain = "yes"
while playAgain == "yes" or playAgain == "y" or playAgain == "Yes" :
    intro()
    pick()
    print("Do you want to play again?")
    playAgain = input() 