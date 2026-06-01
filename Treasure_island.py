import random

print("welcome to treasure island")
start = input("would you like to start the game? 'yes or no'")

if start == "yes":
  print("1.left direction\n"+"2.right direction\n"+"3.mid direction")
  stage_1 =int(input("choose a direction :  "))
  if stage_1 == random.randint(1,3):
    print("you have choosen the 'right path' contineu on the path till the river")
    print("1. wait for a raft\n"+"2. swin to the next island\n"+"3. use a bridge")
    stage_2 =int(input("please choose the option : "))
    if stage_2 == random.randint(1,3):
      print("you have choose the right option and reach the final stage")
      print("1. under the tree\n"+"2. open the door\n"+"3.enter the cave")
      final_stage = int(input("please choose the option to find the hidden treasure :"))
      if final_stage == random.randint(1,3):
        print("you have got the treasure\n"+"YOU ARE THE WINNER")
      else:
       print("you have choosen the wrong option and you lost the treasure\n"+"GAME OVER")
    else:
      print("you have chossen the wrong path and you died\n" +"GAME OVER")
  else:
    print("you have choosen 'wrong path' you fall in river and dead\n"+"GAME OVER")
else:
  print("invalid input")