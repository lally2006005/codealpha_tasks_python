import random

word_bank = ['apple', 'ball', 'cat', 'dog', 'egg', 'fish', 'goat']
target_word = random.choice(word_bank)

history = [] 
lives = 6

print(" ~~~ HANGMAN TIME ~~~ ")
print(f"Goal: Guess the word. You've got {lives} lives. Good luck!")

while lives > 0:
    output = ""
    for char in target_word:
        if char in history:
            output += char
        else:
            output += "__"
    
    print(f"\nProgress: {' '.join(output)}")
    print(f"Used letters: {', '.join(history)}")
    print(f"Lives remaining: {lives}")

    if "_" not in output:
        print(f"\nGood!! You got it: {target_word}")
        break

    user_input = input("Pick a letter: ").lower().strip()

    if not user_input or len(user_input) > 1 or not user_input.isalpha():
        print(">> Just one letter, please.")
        continue
    
    if user_input in history:
        print(f">> You already tried '{user_input}'. Try something else.")
        continue

    history.append(user_input)

    if user_input in target_word:
        print(f"Yep, '{user_input}' this is in the word.")
    else:
        lives -= 1
        print(f"Nope, no in the word '{user_input}'.")

if lives == 0:
    print(f"\nGame over... The word was '{target_word}'. Better luck try again!")