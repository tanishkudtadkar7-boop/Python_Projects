import random
logo = '''


█▀█ █▀█ █▀▀ █▄▀
█▀▄ █▄█ █▄▄ █░█

█▀█ ▄▀█ █▀█ █▀▀ █▀█
█▀▀ █▀█ █▀▀ ██▄ █▀▄

█▀ █▀▀ █ █▀ █▀ █▀█ █▀█ █▀
▄█ █▄▄ █ ▄█ ▄█ █▄█ █▀▄ ▄█

'''

rock = '''

    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

'''

paper = '''

    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

'''

scissor = '''

    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

'''

print(logo)
print("\nwelcome to Rock , Paper and Scissor game ")
print("\nyou have to choose any one Rock, Paper or Scissor ")

hands = [rock,paper,scissor]

guessing = True

while guessing :
  computer_choice = random.randint(0,2)
  your_hand = int(input("\nPlease choose a hand in a number format from below list:\n'0: Rock';\n'1: Paper';\n'2: Scissor';\n'3: To stop the game'\n"))

  if your_hand > 3:
    print("\nInvalid input\nPlease use the provided number for your selection.")

  elif your_hand == 3:
    guessing = False

  elif hands[your_hand] == hands[computer_choice]:
    print(f"\nComputer selected {hands[computer_choice]}")
    print(f"You selected {hands[your_hand]}")
    print("it's a tie 🤝")

  elif hands[your_hand] != hands[computer_choice]:
    if your_hand == 0 and computer_choice == 2:
      print(f"\nComputer selected {hands[computer_choice]}")
      print(f"You selected {hands[your_hand]}")
      print("you win 🎊")

    elif your_hand == 1 and computer_choice == 0:
      print(f"\nComputer selected {hands[computer_choice]}")
      print(f"You selected {hands[your_hand]}")
      print("you win 🎊")

    elif your_hand == 2 and computer_choice == 1:
      print(f"\nComputer selected {hands[computer_choice]}")
      print(f"You selected {hands[your_hand]}")
      print("you win 🎊")

    elif your_hand == 0 and computer_choice == 1:
      print(f"\nComputer selected {hands[computer_choice]}")
      print(f"You selected {hands[your_hand]}")
      print("You Lose 👎")

    elif your_hand == 1 and computer_choice == 2:
      print(f"\nComputer selected {hands[computer_choice]}")
      print(f"You selected {hands[your_hand]}")
      print("You Lose 👎")

    elif your_hand == 2 and computer_choice == 0:
      print(f"\nComputer selected {hands[computer_choice]}")
      print(f"You selected {hands[your_hand]}")
      print("You Lose 👎")


print("hope you enjoyed!")