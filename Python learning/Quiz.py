# ============================================
#   Yes/No Quiz Game — Python Week 1 Project
# ============================================

questions = [
    ("The sun is a star.", True),
    ("Python is a type of snake AND a programming language.", True),
    ("The capital of Finland is Stockholm.", False),
    ("Water boils at 100 degrees Celsius.", True),
    ("Humans have 206 bones.", True),
    ("A spider has 6 legs.", False),
    ("The Great Wall of China is visible from space with the naked eye.", False),
    ("Lightning never strikes the same place twice.", False),
    ("Bananas are berries, but strawberries are not.", True),
    ("The Titanic sank in 1912.", True),
]

def get_answer():
    """Ask the player for a yes/no answer and keep asking until valid."""
    while True:
        answer = input("Your answer (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        elif answer in ("no", "n"):
            return False
        else:
            print("Please type 'yes' or 'no'.")

def play_quiz():
    print("=" * 45)
    print("       WELCOME TO THE YES/NO QUIZ!")
    print("=" * 45)
    print("Answer each statement with yes or no.\n")

    score = 0

    for i, (question, correct_answer) in enumerate(questions, start=1):
        print(f"Question {i} of {len(questions)}:")
        print(f"  {question}")
        
        player_answer = get_answer()

        if player_answer == correct_answer:
            print("  Correct!\n")
            score += 1
        else:
            correct_word = "TRUE" if correct_answer else "FALSE"
            print(f"  Wrong! The correct answer is {correct_word}.\n")

    # Final result
    print("=" * 45)
    print(f"  GAME OVER! You scored {score} out of {len(questions)}.")

    percentage = (score / len(questions)) * 100
    if percentage == 100:
        print("  Perfect score! Are you cheating? 😄")
    elif percentage >= 70:
        print("  Great job! You really know your stuff.")
    elif percentage >= 50:
        print("  Not bad! Keep learning.")
    else:
        print("  Better luck next time!")
    print("=" * 45)

# Run the game
play_quiz()