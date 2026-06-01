import random
print("welcome to password generator\n")
alphabets = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numerics = ['1','2','3','4','5','6','7','8','9','0']
symbol = ['!','@','#','$','%','&','*']
alphabets.extend(['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z'])

user_1 = int(input("how many alphabets you want in your password : "))
user_2 = int(input("how many numerics you want in your password : "))
user_3 = int(input("how many symbols you want in your password : "))

password = []

for i in range(user_1):
  choose_alphabets = random.choice(alphabets)
  password.append(choose_alphabets)

for i in range(user_2):
  choose_numerics = random.choice(numerics)
  password.append(choose_numerics)

for i in range(user_3):
  choose_symbol = random.choice(symbol)
  password.append(choose_symbol)

random.shuffle(password)
print(("\nyour generated password is :")+"".join(password))

