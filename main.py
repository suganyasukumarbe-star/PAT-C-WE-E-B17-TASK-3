import random
def guess_the_number():
    """
        Guess the Number Game
        Computer selects a random number between 1 and 100
        Player keeps guessing until the correct number is found.
        Variables: Set the range and select a random number
    """
lower_bound=1
upper_bound=100
secret_number=random.randint(lower_bound, upper_bound)
attempts=0
print("\n===Welcome to Guess the Number Game===")
print(f"I am thinking of a number between {lower_bound} and {upper_bound}.")
# Loops: Keep asking the user until they guess correctly
while True:
    try:
        user_guess=int(input("Enter your guess: "))
        attempts+=1
        # Conditions: Check the accuracy of the guess
        if user_guess<secret_number:
            print("Too low! Try a higher number.")
        elif user_guess>secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Correct! You found the number in {attempts} attempts.")
            break # Exit the loop when the guess is correct
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
def word_scramble():
    """ Word Scramble Game
        Player gets a scrambled word and has 3 attempts to guess it.
        Given list of words """
words: list[str]=['python', 'javascript', 'java', 'automation', 'pytest', 'guvi', 'selenium']
# Select a random word from the list
original_word=random.choice(words)
""" String Manipulation: Scramble the selected word
        Convert the string to a list of characters, shuffle it, and join it back"""
word_letters=list(original_word)
random.shuffle(word_letters)
scrambled_word="".join(word_letters)
# Ensure the scrambled word isn't accidentally identical to the original word
while scrambled_word==original_word and len(original_word)>1:
    random.shuffle(word_letters)
    scrambled_word="".join(word_letters)
print("\n===Welcome to Word Scramble Game===")
print("Unscramble the given word.")
print("You have 3 attempts.")
print(f"Jumbled word: {scrambled_word}")
# Loops:Allow a limited number of attempts( e.g., 3 tries)
max_attempts=3
for attempt in range (1, max_attempts+1):
    # Get user guess and standardize it using string manipulation (.lower() and .strip())
    guess=input(f"Attempt {attempt}/{max_attempts} - Guess the word: ").strip().lower()
    # Conditions: Check if the player's guess matches the original word
    if guess==original_word:
        print("Correct! You unscrambled the word perfectly.")
        break
    else:
        if attempt<max_attempts:
            print("Wrong guess! Try again.")
        else:
            print(f"Game Over! The correct word was: '{original_word}'")

