'''project12: number guessing game '''
import random 
print("Welcome to the number guessing game")
x= random.randint(1,100)
y = input("choose a diffculty level .Type 'easy' or 'hard' :")
Z= y.lower()
if Z == "easy":
    attempts = 10
    print (f"You have {attempts} attempts to guess the number")
    for i in range(1, attempts + 1):
        user_input = int(input("Guess a number between 1 and 100 :"))
        if user_input == x:
            print("You win")
            break
        elif user_input > x:
            print("Too high")
            print(f"You have {attempts-i} attempts to guess the number")
        elif user_input < x:
            print("Too low")
            print(f"You have {attempts-i} attempts to guess the number")
        else:
            print("You have exhausted all attempts. You lose")
        
elif Z == "hard":
    attempts = 5
    print (f"You have {attempts} attempts to guess the number")
    for i in range(1, attempts + 1):
        user_input = int(input("Guess a number between 1 and 100 :"))
        if user_input == x:
            print("You win")
            break
        elif user_input > x:
            print("Too high")
            print(f"You have {attempts-i} attempts to guess the number")
        elif user_input < x:
            print("Too low")
            print(f"You have {attempts-i} attempts to guess the number")
        else :
            print("You have exhausted all attempts. You lose")
else :
    print("Invalid input")

play_again = input("Do you want to play again? Type 'yes' or 'no': ")#for replay we can use while loop also 
if play_again == "yes":
    import day12
    day12.main()
else:
    print("Thanks for playing!")
