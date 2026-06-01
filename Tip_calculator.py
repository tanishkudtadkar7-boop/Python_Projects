print("welcome to tip calculator!")
bill = float(input("what is your total bil?"))
tip = int(input("what percentage tip would you like to give? '10,12,15'"))
people =int(input("how many people to split the bill?"))
amount = (((tip/100)*bill)+bill)/people
final_amount = round(amount,2)
print(f"each persoun should pay: ₹{final_amount}")