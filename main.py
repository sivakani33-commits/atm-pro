import time
from calc import check_balance, deposit, withdraw

# Account details
account_holder = "siva shankar"
account_number = "1234567890123456"
pin = "1234"
balance = 10000

# Welcome screen
print("\n================================")
print("         WELCOME TO ATM")
print("================================")

print("\nPlease insert your ATM card...")
time.sleep(2)

print("\nCard inserted successfully!")
time.sleep(2)

# PIN verification
entered_pin = input("\nPlease enter your PIN: ")

if entered_pin == pin:

    print("\nPIN verified successfully!")
    time.sleep(2)

    # Account details
    print("\n================================")
    print("       ACCOUNT DETAILS")
    print("================================")

    print("Account Holder :", account_holder)
    print("Account Number :", "X" * (len(account_number) - 4) + account_number[-4:])

    time.sleep(2)

    # ATM menu
    while True:

        print("\n================================")
        print("          ATM MENU")
        print("================================")

        print("1. Withdraw Money")
        print("2. Deposit Money")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("\nPlease select your option: ").strip()

        # WITHDRAW MONEY
        if choice == "1":

            print("\nWithdrawal selected.")

            try:
                amount = float(input("Enter withdrawal amount: ₹"))

                new_balance = withdraw(balance, amount)

                if new_balance is not None:
                    balance = new_balance

                    print("\nPlease wait...")
                    time.sleep(2)

                    print("\nTransaction successful!")
                    print(f"Withdrawn Amount: ₹{amount:.2f}")

                    print(f"Available Balance: ₹{check_balance(balance):.2f}")

                else:
                    print("\nTransaction failed!")
                    print("Insufficient balance or invalid amount.")

            except ValueError:
                print("\nPlease enter a valid amount!")

        # DEPOSIT MONEY
        elif choice == "2":

            print("\nDeposit selected.")

            try:
                amount = float(input("Enter deposit amount: ₹"))

                new_balance = deposit(balance, amount)

                if new_balance is not None:
                    balance = new_balance

                    print("\nProcessing deposit...")
                    time.sleep(2)

                    print("\nDeposit successful!")
                    print(f"Deposited Amount: ₹{amount:.2f}")

                    print(f"Available Balance: ₹{check_balance(balance):.2f}")

                else:
                    print("\nDeposit failed! Invalid amount.")

            except ValueError:
                print("\nPlease enter a valid amount!")

        # CHECK BALANCE
        elif choice == "3":

            print("\nChecking your balance...")
            time.sleep(2)

            print(f"\nAvailable Balance: ₹{check_balance(balance):.2f}")

        # EXIT
        elif choice == "4":

            print("\nPlease wait...")
            time.sleep(2)

            print("\nThank you for using our ATM!")
            print("Have a nice day!")

            break

        # INVALID OPTION
        else:
            print("\nInvalid option! Please try again.")

        # CONTINUE TRANSACTION
        if choice in ["1", "2", "3"]:

            print("\n--------------------------------")

            continue_transaction = input(
                "Do you want another transaction? (YES/NO): "
            ).strip().upper()

            if continue_transaction in ["YES", "Y"]:
                continue

            elif continue_transaction in ["NO", "N"]:
                print("\nThank you for using our ATM!")
                print("Have a nice day!")
                break

            else:
                print("\nInvalid response! Returning to ATM menu.")
                continue

else:

    print("\n================================")
    print("       TRANSACTION FAILED")
    print("================================")

    print("Reason: Invalid PIN")
    print("Please try again with the correct PIN.")
    print("\nThank you for using our ATM!")