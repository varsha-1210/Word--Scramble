import random

words = ["python", "computer", "programming", "keyboard", "monitor"]

# Select a random word
word = random.choice(words)

# Scramble the word
letters = list(word)
random.shuffle(letters)
scrambled = ''.join(letters)

print("Unscramble the word:")
print(scrambled)

guess = input("Your guess: ")

if guess.lower() == word:
    print("Correct! 🎉")
else:
    print("Wrong!")
    print("The correct word was:", word)