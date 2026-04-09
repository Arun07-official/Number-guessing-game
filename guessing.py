import random

def start_game():
    print("--- WELCOME TO THE GUESSING GAME ---")
    print("I'm thinking of a number between 1 and 100.")
    
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed = False

    while not guessed:
        user_input = input("\nEnter your guess (or type 'exit' to quit): ")

        if user_input.lower() == 'exit':
            print(f"Giving up already? The number was {secret_number}. See ya!")
            break

        try:
            guess = int(user_input)
        except ValueError:
            print("That's not a number... try again.")
            continue
        
        attempts += 1

        if guess < 1:
            print("Keep it between 1 and 100, buddy.")
        elif guess > 100:
            print("Too high! The max is 100.")
        elif guess < secret_number:
            print("Too low! Try a bigger number.")
        elif guess > secret_number:
            print("Too high! Try a smaller number.")
        else:
            guessed = True
            print(f"\nBOOM! You got it in {attempts} tries.")
            
            if attempts <= 5:
                print("Wow, you're actually pretty good at this.")
            else:
                print("Took you long enough, but a win is a win.")

if __name__ == "__main__":
    while True:
        start_game()
        
        again = input("\nPlay another round? (y/n): ").lower()
        if again != 'y':
            print("Thanks for playing!")
            break