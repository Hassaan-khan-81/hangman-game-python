# 🎮 Hangman Game - Python

A simple text-based Hangman game built in Python as part of my internship (Task 1).

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Beginner Friendly](https://img.shields.io/badge/Level-Beginner-yellow.svg)

---

## 📋 Task Description

**Goal:** Create a simple text-based Hangman game where the player guesses a word one letter at a time.

### Simplified Scope:
- ✅ Uses a small list of 5 predefined words
- ✅ Limits incorrect guesses to 6
- ✅ Basic console input/output — no graphics or audio

---

## 🎯 How to Play

1. The game randomly selects a secret word
2. Guess one letter at a time
3. You have **6 incorrect guesses** before the hangman is complete
4. Win by guessing all letters before running out of tries!

---

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/Hassaan-khan-81/hangman-game-python.git

# Navigate to the directory
cd hangman-game-python

# Run the game
python hangman.py
```

---

## 🔑 Key Programming Concepts Used

This project demonstrates fundamental Python concepts:

### 1. 🎲 Random Module
```python
import random

word_list = ["python", "coding", "hangman", "computer", "programming"]
selected_word = random.choice(word_list)
```
- Used to select a random word from the predefined list
- `random.choice()` picks one item randomly from a sequence

### 2. 🔄 While Loop
```python
while not game_over:
    # Game logic continues until win or lose
    guess = input("Enter a letter: ")
    # ... process guess ...
```
- Controls the main game loop
- Game continues until player wins or loses
- Also used for replay functionality

### 3. ⚖️ If-Else Statements
```python
if guess in secret_word:
    print("Great! Letter is in the word!")
else:
    incorrect_guesses += 1
    print("Sorry! Letter is not in the word.")
```
- Input validation (checking if input is a single letter)
- Checking if guessed letter is in the word
- Determining win/lose conditions

### 4. 📝 Strings
```python
# String iteration
for letter in word:
    if letter in guessed_letters:
        display += letter + " "
    else:
        display += "_ "

# String methods
guess = input("Enter a letter: ").lower()
guess.isalpha()  # Check if it's a letter
```
- Iterating through characters in a word
- String concatenation for display
- String methods like `.lower()` and `.isalpha()`

### 5. 📋 Lists
```python
# Storing predefined words
word_list = ["python", "coding", "hangman", "computer", "programming"]

# Tracking guessed letters
guessed_letters = []
guessed_letters.append(guess)

# Storing hangman ASCII art stages
stages = [stage0, stage1, stage2, ...]
```
- Storing the word collection
- Keeping track of all guessed letters
- Holding different hangman display stages

---

## 📁 Project Structure

```
hangman-game-python/
│
├── hangman.py      # Main game file
└── README.md       # Project documentation
```

---

## 🎮 Game Features

- **ASCII Art Hangman:** Visual representation of remaining tries
- **Input Validation:** Handles invalid inputs gracefully
- **Replay Option:** Play multiple games in one session
- **Guessed Letters Display:** Shows all previously guessed letters
- **Clear Feedback:** Indicates correct/incorrect guesses

---

## 📸 Sample Output

```
==================================================
       WELCOME TO HANGMAN GAME!
==================================================

Rules:
- Guess the hidden word one letter at a time
- You have 6 incorrect guesses allowed
- Good luck!

The word has 6 letters.

           --------
           |      |
           |      
           |    
           |      
           |     
           -
        
p y _ _ _ _

Enter a letter: t

✓ Great! 't' is in the word!

p y t _ _ _
Guessed letters: p, y, t
```

---

## 🛠️ Technologies Used

- **Python 3.x** - Programming language
- **random module** - For random word selection

---

## 📚 Learning Outcomes

By building this project, I learned:
1. How to use the `random` module for randomization
2. Implementing game loops with `while` statements
3. Using `if-else` for decision making and validation
4. String manipulation and iteration
5. List operations (append, iteration, membership checking)
6. Function organization and code structure
7. User input handling and validation

---

## 👨‍💻 Author

**Internship Task 1**

---

## 📄 License

This project is licensed under the MIT License - feel free to use it for learning!

---

## 🌟 Acknowledgments

- This project was created as part of my internship program
- Thanks to my mentors for the guidance!

---

*Happy Coding! 🐍*
