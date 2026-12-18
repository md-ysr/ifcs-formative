from questions import make_question, check_answer
from scores import save_score, show_scores

def get_number(prompt):
    # Keep asking until the user types a valid number.
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("Please enter a number.")

def get_choice(prompt, options):
    # Keep asking until the user types one of the allowed options.
    while True:
        choice = input(prompt).strip().lower()
        if choice in options:
            return choice
        print("Invalid choice, try again.")

def run_quiz():
    # Ask the questions and return the player's score.
    name = input("\nEnter your name: ").strip() or "Player"
    difficulty = get_choice("Choose difficulty (easy/hard): ", ["easy", "hard"])
    total = int(get_choice("How many questions? (5/10/15): ", ["5", "10", "15"]))

    score = 0
    for i in range(1, total + 1):
        question, answer = make_question(difficulty)
        print(f"\nQuestion {i} of {total}")
        user_answer = get_number(question + " ")

        if check_answer(user_answer, answer):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. The answer was {answer}.")

    print(f"\nWell done {name}, you scored {score}/{total}!")
    save_score(name, score, total)

def show_menu():
    print("\n===== UNIT CONVERSION QUIZ =====")
    print("1. Start quiz")
    print("2. View high scores")
    print("3. Quit")

def main():
    while True:
        show_menu()
        choice = get_choice("Choose an option: ", ["1", "2", "3"])
        if choice == "1":
            run_quiz()
        elif choice == "2":
            show_scores()
        else:
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()