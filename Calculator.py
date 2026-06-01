print("welcome to simple calculator")
num1 = float(input("write first digit"))
num2 = float(input("write second digit"))
operator = input("which mathematical operation? '+,-,/,*'")

if operator == "+":
  print(num1+num2)
elif operator == "-":
  print(num1-num2)
elif operator == "/":
  if num2 == 0:
    print("invalid input")
  else:
    print(num1/num2)
else:
  print(num1*num2)
