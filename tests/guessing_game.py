import random

def guessing_game():

    # 1. Generate a secret number between 1 to 20 
    secret_number = random.randint(1,20)
    attempts = 0

    print("Welcome to the Guessing number")
    print("I am thinking of a number between 1 to 20.")

    # 2. Start a loop untill the user guess the correct number 
    while True:
        try:
            # 3. Get input from the user and convert it to an integer
            guess = int(input('Take a guess:'))
            attempts +=1

            # 4. Check if the guess is too low, too high or correct
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f'Correct you found it in {attempts} attempts. ') 
                break
        
        except ValueError:
            print('❌ Invalid input, Please enter a valid number')

if __name__ == "__main__":
    guessing_game()