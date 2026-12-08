import random

WORDS = ["python", "developer", "computer", "internship", "programming"]

def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6

    print("=== HANGMAN GAME ===")
    print("Guess the word one letter at a time.")

    while wrong_guesses < max_wrong:
        display = " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)
        print(f"\nWord: {display}")
        print(f"Wrong guesses remaining: {max_wrong - wrong_guesses}")

        if all(letter in guessed_letters for letter in secret_word):
            print(f"Congratulations! You guessed the word: {secret_word}")
            return

        guess = input("Enter one letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter. Try another.")
            continue

        guessed_letters.add(guess)
        if guess not in secret_word:
            wrong_guesses += 1
            print("Incorrect guess!")
        else:
            print("Correct guess!")

    print(f"\nGame over! The word was '{secret_word}'.")

if __name__ == "__main__":
    play_hangman()
