chosen_number = 15  

guess = int(input("Guess the number: "))

if guess == chosen_number:
    print("Correc you guessed the number.")
elif guess > chosen_number:
    print("Your guess is too high.")
else:
    print("Your guess is too low.")