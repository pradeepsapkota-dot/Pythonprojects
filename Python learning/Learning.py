questions = [
    ("Water freezes at 0 degrees Celsius.", True),
    ("A bottle is used to drink water.", True),
    ("The sun is a star.", True),
    ("Clouds are white.", True),
    ("A mobile phone is a small computer.", True),
    ("Humans have 209 bones.", False),          # Correct answer: 206
    ("The Earth revolves around the Sun.", True),
    ("Sound travels faster than light.", False),
    ("Humans have 5 senses.", True),
    ("A triangle has 4 sides.", False),
    ("Oxygen is needed for burning.", True),
    ("Fish can live outside water indefinitely.", False),
    ("Plants make food through photosynthesis.", True),
    ("The moon produces its own light.", False),
    ("Ice is a solid form of water.", True),
]
def get_answer():
    while True:
        answer = input("Enter YES or NO: ").strip().lower()
        if answer in ("yes", "y"):
            return True
        elif answer in ("no", "n"):
            return False
        else:
            print("Please Enter yes or no")
def play_quiz():
    print("="*30)
    print("         Simple Quiz")
    print("="*30)
    print("Answer only in YES or No")

    score = 0
    for i,(question,correct_answer) in enumerate(questions, start =1):
        print(f"Question {i} of {len(questions)}")
        print(f"{question}")

        player_answer = get_answer()
        if player_answer == correct_answer:
            print(f"Correct answer\n")
            print("*"*30)
            score = score+1
        else:
            correct = "True" if correct_answer else "False"
            print(f"Wrong! The correct answer is {correct}")
            print("*" *30)

    print("="*30)
    print(f"Game over! You socred {score} out of {len(questions)}")
    percentage = (score / len(questions))*100
    if percentage == 100:
        print("Are you Genius??")
    elif percentage >= 80:
        print("Good Enough")
    elif percentage >= 60:
        print("Need to work on it")
    else:
        print("Better luck next time")
    print("="*30)




play_quiz()

