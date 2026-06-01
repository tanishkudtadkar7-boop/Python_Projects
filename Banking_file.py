print("Welcome to SBI BANK")

balance = 10000

print("Choose the operation : ")
print("1. Check the Balance")
print("2. Withdraw Money")
print("3. Opening the new account")
print("4. Mini Statement")

user_input = int(input("\nEnter the operation by the number : "))

if user_input == 1:
    print(f"Your Current Balance is : {balance}")
    print("Thankyou for visiting SBI BANK Mobile app")
    print("Visit Again")
elif user_input == 2:
    amount = float(input("Enter the amount : "))
    if amount <= 0:
        print("Enter the valid amount")
    else:
        balance -= amount 
        print(f"Your Current balance is {balance}")

elif user_input == 3:
    print("Fill the Folling Form for Opening the new account")
    name = input("Enter your name : ")
    dob = int(input("Enter your birth date"))
    mob_number = int(input("Enter your Mobile Number : "))
    addhar = input("Enter your Addhar card number : ")
    pancard = input("Enter your Pancard number : ")
    address = input("Enter your Address in short : ")
    print("You Information ")
    print(f"Name : {name}")
    print(f"Date of Birth : {dob}")
    print(f"Mobile Number : {mob_number}")
    print(f"Addhar Card Number : {addhar}")
    print(f"Pancard Number : {pancard}")
    print(f"address : {address}")

    print("\nAccount Created Succesfully \n ")
    print("Visit Bank for KYC and adding balance")
else :
    print("Account Number : MKDR5678")
    print("Account Holder : John Kale")
    print("---------------------------------------------\n")
    print("         Particular                  amount  \n")
    print("      Amount debitted               Rs.1000  \n")
    print("      UPI Credeted                  Rs.500   \n")
    print("      Amount Debbited               Rs.1000  \n")
    print(f"      Total Balance                 Rs.{balance}\n")
    print("-------------- End of the Statement -----------")

