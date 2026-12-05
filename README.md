 Hangman Game

A simple text-based Hangman game built in Python as part of the **CodeAlpha Internship Program (Task 1)**.

 Project Description

This is a classic Hangman game where the player tries to guess a hidden word one letter at a time. The player is allowed a maximum of six incorrect guesses. The game randomly selects from a predefined list of words and runs entirely in the console.

 Features

- Random selection from five predefined words
- Letter-by-letter guessing
- Maximum of six incorrect guesses
- Displays the player's current progress
- Tracks incorrect guesses and previously guessed letters
- Prevents repeated guesses
- Clear win and lose messages

 How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open a terminal in the project directory.
4. Run:

```bash
python hangman_game.py
```

How to Play

1. The game randomly chooses a secret word.
2. Undiscovered letters are shown as underscores.
3. Enter one letter when prompted.
4. Correct guesses reveal matching letters.
5. Incorrect guesses count toward the six-guess limit.
6. Reveal the complete word before reaching the guess limit to win.

Available Words

The game can select one of these words:

- `apple`
- `zebra`
- `studio`
- `python`
- `data`

Example

```text
--- HANGMAN GAME ---
You only have 6 incorrect guesses.

Guess the word one letter at a time.

Good luck!

Current word: _ _ _ _ _ _
incorrect_guesses: 0
Letters_guessed:
Guess a letter:
```

Requirements

- Python 3
- No external libraries or packages required
