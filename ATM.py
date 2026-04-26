balance = 10000
transactions = []


def show_balance():
    print("ACCOUNT BALANCE :")
    print("Current Balance :", balance, "Rs")


def deposit_money():
    global balance

    amount = float(input("Enter Amount to Deposit : "))

    if amount > 0:
        balance += amount

        transactions.append(f"Deposited {amount} Rs")

        print("Amount Deposited Successfully!")

    else:
        print("Invalid Amount!")


def withdraw_money():
    global balance

    amount = float(input("Enter Amount to Withdraw : "))

    if amount <= 0:
        print("Invalid Amount!")

    elif amount > balance:
        print("Insufficient Balance!")

    else:
        balance -= amount

        transactions.append(f"Withdrawn {amount} Rs")

        print("Please Collect Your Cash!")
        print("Withdrawal Successful!")


def statement():

    print("MINI STATEMENT")

    if len(transactions) == 0:
        print("No Transactions Yet.")

    else:
        for i in range(len(transactions)):
            print(i + 1, ".", transactions[i])

    print("Available Balance :", balance, "Rs")


def main():

    while True:

        print("""
ATM MENU
1. Display Balance
2. Deposit Money
3. Withdraw Money
4. Statement
5. Exit

""")

        choice = input("Enter Your Choice : ")

        if choice == "1":
            show_balance()

        elif choice == "2":
            deposit_money()

        elif choice == "3":
            withdraw_money()

        elif choice == "4":
            statement()

        elif choice == "5":
            print("Thank You For Using ATM!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


main()