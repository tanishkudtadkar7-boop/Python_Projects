print("Welcome to our Pizzeria Bay!")
size = input("What is your preferred size order? {small,medium,large}: ")
extra_topping = input("Do you want extra topping? {yes,no}: ")
extra_cheese = input("Do you want extra cheese? {yes,no}: ")

cost = 0

if size == "small":
  cost += 100
elif size == "medium":
  cost += 150
elif size == "large":
  cost += 200

if extra_topping == "yes":
    cost += 50
else:
    cost += 0

if extra_cheese == "yes":
    cost += 20
else:
    cost += 0

print(f"Your bill is ₹{cost}. Please pay your bill at counter!")