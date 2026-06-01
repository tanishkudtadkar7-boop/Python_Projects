import random

print("gussing a number with a twist")
print("you have to guess a number in 6 attempts . We will give you a hint wile the number selected is higher or lower\n ")

computer_guess = random.randint(1,100)
guess_1 = int(input("write your first number :  "))

if guess_1 == computer_guess:
  print("number matched\n"+"congragulation")
elif guess_1 > computer_guess:
  print("number is too high , try with smaller number")
elif guess_1 < computer_guess:
  print("number is too low , try with higher number")

guess_2 =int(input("write second number :  "))
if guess_2 == computer_guess:
    print("number matched\n"+"congragulation")
elif guess_2 > computer_guess:
    print("number is too high , try with smaller number")
elif guess_2 < computer_guess:
    print("number is too low , try with higher number")

guess_3 =int(input("write third number :  "))
if guess_3 == computer_guess:
      print("number matched\n"+"congragulation")
elif guess_3 > computer_guess:
      print("number is too high , try with smaller number")
elif guess_3 < computer_guess:
      print("number is too low , try with higher number")

guess_4 =int(input("write fourth number :  "))
if guess_4 == computer_guess:
      print("number matched\n"+"congragulation")
elif guess_4 > computer_guess:
      print("number is too high , try with smaller ")
elif guess_4 < computer_guess:
      print("number is too low , try with higher number")

guess_5 = int(input("write fifth number :  "))
if guess_5 == computer_guess:
      print("number matched\n"+"congragulation")
elif guess_5 > computer_guess:
      print("number is too high , try with smaller number")
elif guess_5 < computer_guess:
      print("number is too low , try with higher number")
guess_6 = int(input("write last number :  "))

if guess_6 == computer_guess:
      print("number matched\n"+"congragulation")
elif guess_6 > computer_guess:
      print("number is too high , try with smaller number")
elif guess_6 < computer_guess:
      print("number is too low , try with higher number")
else:
    print("number not matched")

print("the guessed number is :"+str(computer_guess))

guess_list =[guess_1,guess_2,guess_3,guess_4,guess_5,guess_6]
print("your guessed numbers are :"+str(guess_list))

print("thankyou for playing")