import random

def hangman():
    words = ['python', 'hangman', 'challenge', 'programming', 'computer']
    word = random.choice(words)
    guessed = set()
    attempts = 6

    while attempts > 0:
        display = ''.join([ch if ch in guessed else '_' for ch in word])
        print("Word:", display)

        if display == word:
            print("Congratulations! You guessed the word.")
            break

        guess = input("Enter a single alphabet: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Try again.")
            continue

        if guess in guessed:
            print("You already guessed that letter.")
            continue

        guessed.add(guess)

        if guess not in word:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

    else:
        # Runs if the loop exits without a break → player lost
        print(f"Game over! The word was '{word}'.")

hangman()
