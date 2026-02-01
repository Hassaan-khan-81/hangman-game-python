# ============================================
# TASK 1: HANGMAN GAME
# Internship Project - Text-Based Word Guessing Game
# ============================================
# Key Concepts Used:
# - random module (for selecting random word)
# - while loop (for game loop)
# - if-else statements (for game logic)
# - strings (for word manipulation)
# - lists (for storing guessed letters and word list)
# ============================================

import random

def display_hangman(tries):
    """
    Display the hangman figure based on remaining tries.
    Uses a list of strings to show different stages.
    """
    stages = [
        # Stage 6: Full hangman (Game Over)
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        """,
        # Stage 5: One leg
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
           -
        """,
        # Stage 4: Body and arms
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
           -
        """,
        # Stage 3: Body and one arm
        """
           --------
           |      |
           |      O
           |     \\|
           |      |
           |     
           -
        """,
        # Stage 2: Head and body
        """
           --------
           |      |
           |      O
           |      |
           |      |
           |     
           -
        """,
        # Stage 1: Just head
        """
           --------
           |      |
           |      O
           |    
           |      
           |     
           -
        """,
        # Stage 0: Empty gallows (Start)
        """
           --------
           |      |
           |      
           |    
           |      
           |     
           -
        """
    ]
    return stages[tries]


def get_random_word():
    """
    Select a random word from the predefined word list.
    Using the random module to pick a word.
    """
    # List of 5 predefined words (as per task requirement)
    word_list = ["python", "coding", "hangman", "computer", "programming"]
    
    # Using random.choice() to select a random word
    selected_word = random.choice(word_list)
    return selected_word


def display_word(word, guessed_letters):
    """
    Display the word with guessed letters revealed.
    Unguessed letters are shown as underscores.
    Uses string manipulation and list concepts.
    """
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display


def play_hangman():
    """
    Main game function that runs the Hangman game.
    Uses while loop for game progression.
    """
    print("\n" + "=" * 50)
    print("       WELCOME TO HANGMAN GAME!")
    print("=" * 50)
    print("\nRules:")
    print("- Guess the hidden word one letter at a time")
    print("- You have 6 incorrect guesses allowed")
    print("- Good luck!\n")
    
    # Get a random word from our word list
    secret_word = get_random_word()
    word_length = len(secret_word)
    
    # Initialize game variables
    guessed_letters = []  # List to store all guessed letters
    incorrect_guesses = 0  # Counter for wrong guesses
    max_incorrect = 6  # Maximum allowed incorrect guesses
    game_over = False  # Boolean to control game loop
    
    print(f"The word has {word_length} letters.")
    print(display_hangman(incorrect_guesses))
    print(display_word(secret_word, guessed_letters))
    
    # Main game loop - continues while game is not over
    while not game_over:
        # Get player input
        guess = input("\nEnter a letter: ").lower()
        
        # Input validation using if-else
        if len(guess) != 1:
            print("Please enter only one letter at a time!")
            continue
        elif not guess.isalpha():
            print("Please enter a valid letter (a-z)!")
            continue
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter!")
            continue
        
        # Add the guess to our list of guessed letters
        guessed_letters.append(guess)
        
        # Check if guess is in the secret word
        if guess in secret_word:
            print(f"\n✓ Great! '{guess}' is in the word!")
        else:
            incorrect_guesses += 1
            remaining = max_incorrect - incorrect_guesses
            print(f"\n✗ Sorry! '{guess}' is not in the word.")
            print(f"You have {remaining} incorrect guesses left.")
        
        # Display current game state
        print(display_hangman(incorrect_guesses))
        print(display_word(secret_word, guessed_letters))
        print(f"Guessed letters: {', '.join(guessed_letters)}")
        
        # Check win condition - all letters guessed
        word_guessed = True
        for letter in secret_word:
            if letter not in guessed_letters:
                word_guessed = False
                break
        
        if word_guessed:
            print("\n" + "=" * 50)
            print("🎉 CONGRATULATIONS! YOU WON! 🎉")
            print(f"The word was: {secret_word}")
            print("=" * 50)
            game_over = True
        
        # Check lose condition - too many incorrect guesses
        elif incorrect_guesses >= max_incorrect:
            print("\n" + "=" * 50)
            print("💀 GAME OVER! You ran out of guesses!")
            print(f"The word was: {secret_word}")
            print("=" * 50)
            game_over = True


def main():
    """
    Main function to run the game with replay option.
    """
    play_again = True
    
    # While loop for replay functionality
    while play_again:
        play_hangman()
        
        # Ask if player wants to play again
        response = input("\nWould you like to play again? (yes/no): ").lower()
        
        # If-else to check player's response
        if response in ['yes', 'y']:
            play_again = True
        else:
            play_again = False
            print("\nThanks for playing Hangman! Goodbye! 👋\n")


# Entry point of the program
if __name__ == "__main__":
    main()
