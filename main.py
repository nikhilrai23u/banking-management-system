from account import create_account
from transaction import deposit, check_balance

while True:
    print("\n===== BANK SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        deposit()

    elif choice == "3":
        check_balance()

    elif choice == "4":
        print("Goodbye")
        break

    else:
        print("Invalid Choice")