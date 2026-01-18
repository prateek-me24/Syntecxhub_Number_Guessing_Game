import random

print("Number Guessing Game")
print("Choose dificulty:")
print("1. Easy (1-10)")
print("2. Medium (1-50)")
print("3. Hard (1-100)")


level = int(input("Enter level: "))


if level == 1:
    max_num = 10

elif level == 2:
    max_num = 50

elif level == 3:
    max_num = 100

else:
    print("Invalid level, defaulting to Easy")
    max_num = 10

num = random.randint(1, max_num)
attempts = 0
your_best = None

while True:
    while True:
        guess = int(input(f"Guess the number (1 to {max_num}):"))
        attempts += 1

        if guess < num:
            print("Too low! Try higher.")
        elif guess > num:
            print("Too high! Try lower.")
        else:
            print("Congratulations! You guessed it.")
            print("Attempts: ", attempts)
            break

    
    
    if your_best is None or your_best > attempts:
        your_best = attempts
        print("New Best Score!")
    else:
        print("Best Score:", your_best)
        
    choose = input("Are you want to play again? (y/n): ").lower()
    if choose != "y":
        break  



