account = {}
transactions = []

def create_account():
    name = input("Enter your name: ")
    account_no = input("Enter account number: ")
    balance = float(input("Enter initial deposit: "))
    account["name"] = name
    account["account_no"] = account_no
    account["balance"]  = balance


    print("Account Created Successfully!")
    print("Account Holder:", name)
    print("Account Number:", account_no)
    print("Balance: Rs.", balance)

def deposit_money():
 if not account:
    print("Please Create an Account First!")
    return
 amount = float(input("Enter deposit amount: "))
 if amount <= 0:
    print("Please Enter a Valid Amount!")
    return
 account["balance"] += amount
 transactions.append("Deposited Rs. " + str(amount))
 print("Deposit Amount: Rs.", amount)
 print("deposit successfully!")

def withdraw_money():
    if not account:
        print("Please Create an Account First!")
        return

    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0: 
        print("Please Enter a Valid Amount!")
        return

    if amount <= account["balance"]:
        account["balance"] -= amount
        transactions.append("Withdrawn Rs. " + str(amount))
        print("Withdrawal Successful!")
    else:
        print("Insufficient Balance!")
    
def check_balance():
   if not account:
    print("Please Create an Account First!")
    return
   print("Your Current Balance: Rs.", account["balance"])

def account_details():
    print("account holder details ")
    if not account:
     print("Please Create an Account First!")
     return
    print("Name : ", account["name"])
    print("Account Number : ", account["account_no"])
    print("account details displayed successfully!")

def transaction_history():
    print("transaction history")
    if not account:
     print("Please Create an Account First!")
     return
    for transaction in transactions:
      print(transaction)
    print("transaction history displayed successfully!")

while True:
 print("================================")
 print("     WELCOME TO ABC BANK")
 print("================================")
 print("Banking Management System")

 print("1. Create Account")
 print("2. Deposit Money")
 print("3. Withdraw Money")
 print("4. Check Balance")
 print("5. Account Details")
 print("6. Transaction History")
 print("7. Exit")

 print("================================")

 choice = input("Enter your choice: ")

 print("Your selected option is:", choice)

 if choice == "1":
    create_account()

 elif choice == "2":
    deposit_money()

 elif choice == "3":
    withdraw_money()

 elif choice == "4":
   check_balance()

 elif choice == "5":
    account_details()

 elif choice == "6":
    transaction_history()

 elif choice == "7":
    print("Thank you for using ABC Bank!")
    break
 else:
    print("Invalid Choice! Please try again.")



  