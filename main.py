from acc import *
from test import *

def main():
    while True:
        print("\n=== Bank System Menu ===")
        print("1. Create a new account")
        print("2. Update an existing account")
        print("3. Deposit/Withdraw")
        print("4. Check member status")
        print("Q. Quit")

        choice = input("Enter your choice: ").strip().lower()

        if choice == 'q':
            print("Exiting program...")
            break

        elif choice == '1':
            create_account()

        elif choice == '2':
            acc_id = input("Enter account ID to update: ")
            update_account(acc_id)

        elif choice == '3':
            acc_id = input("Enter account ID: ")
            action = input("Deposit or Withdraw (d/w): ").strip().lower()
            amount = float(input("Enter amount: "))

            if action == 'd':
                deposit(acc_id, amount)
            elif action == 'w':
                withdraw(acc_id, amount)
            else:
                print("Invalid transaction type.")

        elif choice == '4':
            acc_id = input("Enter account ID: ")
            check_status(acc_id)

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
    #TestBank.run_unit_test()  # run tests separately