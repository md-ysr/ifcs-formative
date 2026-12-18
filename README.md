# Unit Conversion Quiz

A simple terminal quiz that tests you on converting between units such as km to m, kg to g and hours to minutes.

## User Documentation

### How to run

You need Python 3.6 or newer. No extra packages are needed.

```
python main.py
```

(On Mac/Linux you may need `python3 main.py`.)

### How to use

1. From the main menu, type `1` to start a quiz.
2. Enter your name.
3. Choose a difficulty:
   - **easy**: numbers from 1 to 10
   - **hard**: numbers from 2 to 50
4. Choose how many questions you want (5, 10 or 15).
5. Type your answer as a number and press Enter. You will be told if you were right, and shown the correct answer if not.
6. At the end you see your score, and it is saved.
7. Type `2` at the main menu to see the top 5 high scores, or `3` to quit.

Example:

```
Question 1 of 5
How many m are in 3 km? 3000
Correct!
```

## Technical Documentation

### Files

| File | Purpose |
|------|---------|
| `main.py` | Starts the program. Shows the menu, runs the quiz and handles user input. |
| `questions.py` | Makes random questions and checks answers. |
| `scores.py` | Saves scores to `scores.txt` and shows the high score table. |

### How the code works

**questions.py**
- `CONVERSIONS` is a list of tuples like `("km", "m", 1000)`, meaning 1 km = 1000 m.
- `make_question(difficulty)` picks a random conversion and a random number. Half the time it asks big → small (multiply), the other half small → big (divide). For the second kind, the starting number is always a multiple of the factor, so the answer is always a whole number.
- `check_answer(user_answer, correct_answer)` returns `True` if the two numbers are within 0.01 of each other.

**scores.py**
- `save_score(name, score, total)` adds a line like `Sam,4,5` to `scores.txt`.
- `load_scores()` reads the file and sorts the scores from highest to lowest. If the file does not exist yet, it returns an empty list.
- `show_scores()` prints the top 5.

**main.py**
- `get_number(prompt)` keeps asking until the user enters a valid number, so typing letters doesn't crash the program.
- `get_choice(prompt, options)` keeps asking until the user picks one of the allowed options.
- `run_quiz()` asks for the settings, loops through the questions, keeps the score and saves it.
- `main()` shows the menu in a loop until the user quits.

### Adding a new conversion

Add a tuple to `CONVERSIONS` in `questions.py`, for example:

```python
("weeks", "days", 7),
```
