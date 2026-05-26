import random as r

def get_prompt(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid! Please type an integer value")

def get_level():
    while True:
        select = input("Enter the level you want to play (1/2/3): ").strip()
        if select in ("1", "2", "3"):
            return select
        print("Invalid! Please type 1, 2 or 3.")

def play_game(max_guess):
    correct_answer = r.randint(0, 100)
    guess_left = max_guess
    while guess_left > 0:
        number = get_prompt("Enter a number to guess (0-100): ")
        if not (0 <= number <= 100):
            print("Invalid! Enter a number between 0 and 100")
            continue
        if number == correct_answer:
            print(f"Hooray! You guessed it in {max_guess - guess_left + 1} guess(es)!")
            return True
        elif number < correct_answer:
            print("Too low! Try higher ↑")
        else:
            print("Too high! Try lower ↓")
        guess_left -= 1
        print(f"Guesses left: {guess_left}\n")

    print("=" * 30)
    print("    💀💀💀 Game Over 💀💀💀")
    print("=" * 30)
    print(f"The correct answer was {correct_answer}")
    return False

def play_again():
    while True:
        choice = input("Play again? (y/n): ").strip().lower()
        if choice in ("y", "n"):
            return choice == "y"
        print("Please enter y or n only")

def main():
    print("=" * 30)
    print("       Guess the Number")
    print("=" * 30)

    levels = {"1": ("Easy", 10), "2": ("Medium", 7), "3": ("Hard", 5)}
    print("Select a level:\n")
    for key, (name, guesses) in levels.items():
        print(f"  {key}. {name} ({guesses} guesses)")

    select = get_level()
    level_name, max_guesses = levels[select]
    print(f"\nStarting {level_name} mode! You have {max_guesses} guesses. Good luck!\n")

    while True:
        play_game(max_guesses)
        if not play_again():
            print("Thanks for playing! Bye 👋")
            break

main()