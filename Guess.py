import random
logo ="""
  _____                   __  __         _  __           __          
 / ___/_ _____ ___ ___   / /_/ /  ___   / |/ /_ ____ _  / /  ___ ____
/ (_ / // / -_|_-<(_-<  / __/ _ \/ -_) /    / // /  ' \/ _ \/ -_) __/
\___/\_,_/\__/___/___/  \__/_//_/\__/ /_/|_/\_,_/_/_/_/_.__/\__/_/   
                                                                     
"""
print(logo)

comp_num = random.randint(1,100)
print("Welcome to the Number Game")
print("I am thinking of a number between 1 and 100")
diff = input("enter the difficulty (easy) or (hard) :").lower()

if diff == "easy":
    chances = 10
elif diff == "hard":
    chances = 5
else:
    print("Enter the correct choice")


game_end = False

while not game_end:
    print("You have ",chances,"chances left")
    guess = int(input("Enter your guess: "))

    if guess == comp_num:
        print("You have won, you guessed the correct number", comp_num)
        game_end = True

    else:
        if guess>comp_num:
            print("Too High")
            chances -= 1
        else:
            print("Too Low")
            chances -= 1

        if chances == 0 :
            print ("You LOST")
            game_end = True
