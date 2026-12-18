import random

# Each conversion is (big unit, small unit, how many small units in one big unit)
CONVERSIONS = [
    ("km", "m", 1000),
    ("m", "cm", 100),
    ("cm", "mm", 10),
    ("kg", "g", 1000),
    ("tonnes", "kg", 1000),
    ("litres", "ml", 1000),
    ("hours", "minutes", 60),
    ("minutes", "seconds", 60),
    ("days", "hours", 24),
    ("feet", "inches", 12),
]

def make_question(difficulty):
    # Return a random question as (question text, correct answer)
    big, small, factor = random.choice(CONVERSIONS)

    if difficulty == "easy":
        number = random.randint(1, 10)
    else:
        number = random.randint(2, 50)

    # Half the time convert big -> small, the other half small -> big
    if random.choice([True, False]):
        question = f"How many {small} are in {number} {big}?"
        answer = number * factor
    else:
        question = f"How many {big} are in {number * factor} {small}?"
        answer = number

    return question, answer

def check_answer(user_answer, correct_answer):
    # Return True if the user's answer is right
    return abs(user_answer - correct_answer) < 0.01