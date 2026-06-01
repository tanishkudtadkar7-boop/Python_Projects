import random
print("welcome to hangman\n")
print("you have to guess the word in given lives\n"+"\nYou have only 7 lives\n")

word_list = [
    "apple", "banana", "orange", "grape", "cherry",
    "python", "laptop", "mouse", "keyboard", "screen",
    "school", "pencil", "notebook", "student", "teacher",
    "happy", "jungle", "monkey", "tiger", "elephant",
    "robot", "magic", "castle", "dragon", "wizard",
    "cloud", "sunset", "rainbow", "forest", "desert"
]

computer_choice = random.choice(word_list)
# print(computer_choice)

display = []
lives = 7

for letter in computer_choice:
  display += "_"
print(" ".join(display))

while lives > 0 and "_" in display:
  guess = input("\nGuess the letter: ")

  if guess in computer_choice:
    for i in range(len(computer_choice)):
      if guess == computer_choice[i]:
        display[i] = guess
    print(" ".join(display))

  else:
    lives -= 1
    print(f"\nWrong Guess try again you have {lives} chance left.")

if "_" not in display:
  print("\n"+"".join(display).title())
  print("Congragulations You Won!")
else:
  print(f"\nYou Loose!\nThe word was {computer_choice.title()}")