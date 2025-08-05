"""ATM Simulator
Input: PIN, amount, operation type
Process: Withdraw, deposit, retry limit
Data: Strings, loops, if-else"""

name = input("Enter your name :")
print(f"Hey! Welcome {name}!")
Max_Tries = 3
balance = 5000
correct_pin = 123456
tries = 0

while tries <= Max_Tries:
    pin = int(input("Please enter your PIN :"))
    if pin == correct_pin:
        print("✅ PIN verified successfully.")
        break
    else:
        print("❌ Incorrect PIN. Please try again.")
        tries += 1
else:
    print("You reached out the limit ")
    exit()

while True:
    print("Choose Service which you want....")
    print("Choose 1 for Withdraw")
    print("Choose 2 for deposit")
    print("choose 3 for balance check")
    print("Choose 4 for exit")

    user = input("enter your choice:")

    if user == '1':

        amount = int(input("Enter the amount you want to withdraw:"))

        if amount <= 0:
            print("❌ Amount must be greater than zero.")
        elif amount > balance:
            print("Sorry! You dont have enough balance.")
            print(f"Firstly You Shoud Deposite Minimum {amount}")
            print("If you want to deposite at this time plese enter your amount you want to deposit:")
            deposite = int(input("Enter the amount you want to deposite:"))
            balance = balance + deposite
            print(f"Your balance is {balance}")
            print(f"{amount} withdraw successfully!!")
            balance = balance - amount
            print(f"Your remaining balance is {balance}")
        elif amount <= balance:
            balance = balance - amount
            print(f"✅ ₹{amount} withdrawn successfully.")
            print(f"💰 Remaining balance: ₹{balance}")
        else:
            print("Invalid choice")

    if user == '2':
        amount = int(input("Enter the amount you want to deposit:"))
        balance = balance + amount
        print(f"{amount} deposit successfully!!")

    elif user == '3':
        print(f"Your balance is {balance}")

    elif user == '4':
        print("Thank you for using our ATM")
        break

    else:
        print("Invalid choice")
