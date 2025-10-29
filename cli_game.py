from game_logic import NumberGuessGame

def play_cli():
    print("Welcome to the Number Guessing Game!")
    game = NumberGuessGame()
    while True:
        try:
            guess = int(input(f"Enter your guess ({game.low}-{game.high}): "))
            result = game.check_guess(guess)
            print(result)
            if "Correct" in result:
                again = input("Play again? (y/n): ").strip().lower()
                if again == 'y':
                    game = NumberGuessGame()
                else:
                    break
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    play_cli()
