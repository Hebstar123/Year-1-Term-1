import random
LOWEST = 1
HIGHEST = 100
MAX_GUESSES = 5

def get_guess(attempt):
    while True:
        text = input(f"Guess {attempt} of {MAX_GUESSES}: ")
        try:
            guess = int(text)
        except ValueError:
            print("Enter a whole number.")
            continue
        if LOWEST <= guess <= HIGHEST:
            return guess
        print(f"Enter a number from {LOWEST} to {HIGHEST}.")


def play_game(secret):
    for attempt in range(1, MAX_GUESSES + 1):
        guess = get_guess(attempt)
        if guess == secret:
            print(f"Correct! You win, on guess number {attempt} of your {MAX_GUESSES} guesses.")
            return True
        print("No that's too low." if guess < secret else "Unfortunately that's too high.")
    print(f"You lose as you used all your guesses. The number was {secret}. Haha.")
    return False


def main():
    print(f"Hmmm... I am thinking of a number from {LOWEST} to {HIGHEST}. Good luck.")
    try:
        play_game(random.randint(LOWEST, HIGHEST))
    except (KeyboardInterrupt, EOFError):
        print("\nGame cancelled. Goodbye!")
if __name__ == "__main__":
    main()
