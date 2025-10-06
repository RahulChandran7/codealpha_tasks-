import random

# Step 1: Predefined list of words
words = ["python", "hangman", "computer", "science", "program", "level", "coding"]

# Step 2: Randomly select one word
word_to_guess = random.choice(words)
guessed_letters = []  # To store correct and incorrect guesses
attempts_left = 6     # Limit of incorrect guesses

# Step 3: Display setup
print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("_ " * len(word_to_guess))  # initial blanks

# Step 4: Main game loop
while attempts_left > 0:
    guess = input("\nEnter a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only a single alphabetic character.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try a new one.")
        continue

    # Add guess to guessed letters
    guessed_letters.append(guess)

    # Step 5: Check if guess is correct
    if guess in word_to_guess:
        print("Good guess!")

    else:
        attempts_left -= 1
        print(f"Wrong guess! You have {attempts_left} attempts left.")

    # Step 6: Show current progress
    display_word = ""
    for letter in word_to_guess:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord: ", display_word)

    # Step 7: Check if player has guessed all letters
    if all(letter in guessed_letters for letter in word_to_guess):
        print("\n🎉 Congratulations! You guessed the word correctly!")
        break

# Step 8: End condition
if attempts_left == 0:
    print("\n😢 Game Over! You're out of attempts.")
    print(f"The word was: {word_to_guess}")
