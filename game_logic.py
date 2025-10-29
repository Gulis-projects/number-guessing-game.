import random

class NumberGuessGame:
    def __init__(self, low=1, high=100):
        self.low = low
        self.high = high
        self.secret = random.randint(low, high)
        self.attempts = 0

    def check_guess(self, guess: int) -> str:
        self.attempts += 1
        if guess < self.secret:
            return "Too low! Try a higher number."
        elif guess > self.secret:
            return "Too high! Try a lower number."
        else:
            return f"Correct! You guessed it in {self.attempts} attempts."
