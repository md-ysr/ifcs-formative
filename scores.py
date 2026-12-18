SCORES_FILE = "scores.txt"

def save_score(name, score, total):
    # Add a score to the end of the scores file
    with open(SCORES_FILE, "a") as file:
        file.write(f"{name},{score},{total}\n")

def calculate_percentage(score, total):
    # Return the percentage score, or 0 if total is 0
    if total <= 0:
        return 0.0
    return (score / total) * 100

def load_scores():
    # Return a list of (name, score, total), highest percentage first.
    scores = []
    try:
        with open(SCORES_FILE, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    scores.append((parts[0], int(parts[1]), int(parts[2])))
    except FileNotFoundError:
        pass  # no scores saved yet

    scores.sort(key=lambda s: calculate_percentage(s[1], s[2]), reverse=True)
    return scores

def show_scores():
    # Print the top 5 scores.
    scores = load_scores()
    print("\n===== HIGH SCORES =====")
    if not scores:
        print("No scores yet.")
    for i, (name, score, total) in enumerate(scores[:5], start=1):
        percentage = calculate_percentage(score, total)
        print(f"{i}. {name} - {score}/{total} ({percentage:.1f}%)")
    print("=======================")
