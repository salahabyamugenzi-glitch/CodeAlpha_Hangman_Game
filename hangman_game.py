def list():
    word_list = ["Apple", "Zebra", "Studio", "Python", "Data"]
    secret_word = word_list.pop()
    print(secret_word)
    
def display_word(secret_word):
    display = ["_"] * len(secret_word)
    for letter in secret_word:
        print("_")  

incorrect_guesses = 0
max_incorrect_guesses = 6
guessed_letters = []

while incorrect_guesses < max_incorrect_guesses and "_" in display:

    print("Current word: " + " ".join(display))
    print("incorrect_guesses: " + str(incorrect_guesses))
    print("Letters_guessed: " + " ".join(guessed_letters))

    input_letter = input("Guess a letter: ").lower()

    if input_letter in guessed_letters:
        print("You already guessed that letter! Try again.")
        continue

    guessed_letters.append(input_letter)

    if input_letter in secret_word.lower():
        print("Good guess!")
        for index, letter in enumerate(secret_word.lower()):
            if letter == input_letter:
                display[index] = secret_word[index]
    else:
        incorrect_guesses =incorrect_guesses + 1
        print("Wrong guess.")


if "_" not in display:
    print("Congratulations! You've won!")
    print("The word was: " + secret_word)
else:
    print("Game Over! You loose.")
    print("The word was: " + secret_word)




