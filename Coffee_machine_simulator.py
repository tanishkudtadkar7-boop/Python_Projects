#Resources
raw_material = {
    'coffee': 300,
    'water': 500,
    'milk': 600,
}

def show_resources():
    print("\nAvailable resources:")
    for key, value in raw_material.items():
        print(f"{key}: {value}ml")
ordering = True

while ordering:
  user_input = input("Do you want to ON the machine 'yes or no ' ")
  if user_input == 'yes':
    print("welcome to coffee machine")
    user = input("\nwhat do you want to order 'espresso , latte or cappuccino' : ")

    product = {
        'latte': {
            'coffee': 30,
            'water': 120,
            'milk': 60,
            'price': 55,
        } ,

        'cappuccino': {
            'coffee': 40,
            'water': 100,
            'milk': 70,
            'price': 75,
        } ,

        'espresso': {
            'coffee': 20,
            'water': 60,
            'milk': 30,
            'price': 45,
        }
    }

    print(f"\nyou have ordered {user}"+" it costs :" )
    print(product[user]['price'])
    payment = input("\nHow would you like to payment by cash or online  :")
    if payment == 'cash':
      notes = int(input("\nplease enter the amount of note : "))
      exchange = notes - int(product[user]['price'])
      print(f"\nplease take your remaing amount : {exchange}")
    else:
      print("\nplease pay online")
      raw_material['coffee'] -= product[user]['coffee']
      raw_material['water'] -= product[user]['water']
      raw_material['milk'] -= product[user]['milk']
  else:
    print("\nthankyou for coming")

  user_input = input("\ndo you want to OFF the machine 'yes or no ' ")
  if user_input == 'yes':
    ordering = False
    print("thankyou for coming")
    show_resources()

  else:
    print("invalid input")