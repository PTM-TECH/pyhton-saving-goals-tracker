print("********************")
print("Savings Goal Tracker")
print("********************")

savings_goal = 20000

current_savings = 0

while True:
    deposit_amount = input("Kindly deposit to reach your target! (q or quit): ").lower()
    
    if deposit_amount == "q" or deposit_amount == "quit":
        break
    try:
        deposit_amount = int(deposit_amount)
    except ValueError:
        print("Kindly enter a valid value")
        continue
    current_savings += deposit_amount
    print(f"You have successfully deposited Ksh {deposit_amount} to your savings account")
    balance = savings_goal - current_savings
    print(f"You're Ksh {balance} from achieving your target. Keep going!")
    
    if current_savings >= savings_goal:
        print("**********************************************")
        print(f"Congratulations! You have reached your target of Ksh {savings_goal}.")
        print("**********************************************")
        break