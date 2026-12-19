
import random

# --------------------------------
# HARSHINI'S HANGMAN GAME
# --------------------------------

print("=" * 40)
print("       HARSHINI'S HANGMAN GAME")
print("=" * 40)

print("\nWelcome, Player!")
print("Guess the hidden word one letter at a time.")
print("You have only 6 incorrect attempts.\n")

# Step 1: Store the available words
words = ["python", "developer", "computer", "program", "keyboard"]

# Step 2: Select a random word
secret_word = random.choice(words)

# Step 3: Create hidden letters
guessed_word = ["_"] * len(secret_word)

# Step 4: Track guessed letters and attempts
guessed_letters = []
wrong_attempts = 0
max_attempts = 6

# Step 5: Start the game
while wrong_attempts < max_attempts and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Wrong attempts:", wrong_attempts, "/", max_attempts)

    if guessed_letters:
        print("Letters already guessed:", ", ".join(guessed_letters))

    # Get a letter from the player
    guess = input("\nEnter one letter: ").lower().strip()

    # Validate user input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter. Try another!")
        continue

    guessed_letters.append(guess)

    # Check whether the letter exists
    if guess in secret_word:
        print("Good guess! You found a letter.")

        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                guessed_word[index] = guess

    else:
        wrong_attempts += 1
        print("Sorry! That letter is not in the word.")

# Step 6: Display the final result
print("\n" + "=" * 40)

if "_" not in guessed_word:
    print("CONGRATULATIONS! YOU WON!")
    print("You guessed the word:", secret_word)
else:
    print("GAME OVER! Better luck next time.")
    print("The correct word was:", secret_word)

print("=" * 40)
print("Thank you for playing Harshini's Hangman Game!")
