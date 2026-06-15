import random

secret_number = random.randint(1, 100)

# attempts = 0

print("Welcome to Number Guessing Game")
print("Guess the number (1 to 100)")
print("You have 3 changes")

for i in range(3):
    guess = int(input("Enter your guess (1-100): "))

    # attempts += 1

    if guess == secret_number:
        print("Congratulations! You Win!")
        break

    elif guess > secret_number:
        print("Too High!")
    
    else:
        print("Too Low!")

else:
    print("You Lost!")
    print("Number was :-",secret_number)
