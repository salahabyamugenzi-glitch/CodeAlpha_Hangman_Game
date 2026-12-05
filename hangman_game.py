import random

words = ["apple", "zebra", "studio", "python", "data"]

secret_word = random.choice(words)

display = ["_"] * len(secret_word)
    
 

incorrect_guesses = 0
max_incorrect_guesses = 6
guessed_letters = []

print("\n--- HANGMAN GAME ---")
print(f"You only have {max_incorrect_guesses} incorrect guesses.\n")
print("Guess the word one letter at a time.\n")
print("Good luck!\n")

while incorrect_guesses < max_incorrect_guesses and "_" in display:

    print("Current word:" + " ".join(display))
    print("incorrect_guesses: " + str(incorrect_guesses))
    print("Letters_guessed: " + " ".join(guessed_letters))

    input_letter = input("Guess a letter: ").lower()

    if input_letter in guessed_letters:
        print("You already guessed that letter! Try again.\n")
        continue

    guessed_letters.append(input_letter)

    if input_letter in secret_word.lower():
        for index, letter in enumerate(secret_word.lower()):
            if letter == input_letter:
                display[index] = secret_word[index]
                print("Good guess!\n")
    else:
        incorrect_guesses =incorrect_guesses + 1
        print("Wrong guess.\n")


if "_" not in display:
    print("Congratulations! You've won!")
    print("The word was: " + secret_word)
else:
    print("Game Over! You loose.")
    print("The word was: " + secret_word)




