import random

range = input("Enter a number: ")
if range.isdigit():
    range = int(range)
    if range <= 0:
        print("PLease enter a number greater than zero: ")
        quit()
else:
    print("Please enter a number: ")
    
random_number = random.randint(0, range)
guesses = 0

while True:
    guesses += 1
    user_guess = input("Guess the number: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("Please enter a number: ")
        continue


    if user_guess == random_number:
        print("You got it!")
        break
    elif user_guess > random_number:
        print("You are above the number!")
    else:
        print("You are below the number!")

print("You guessed the number in", guesses, "guesses")

    
