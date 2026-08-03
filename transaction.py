from db import cursor, conn

def deposit():
    acc = int(input("Account No: "))
    amount = float(input("Amount: "))

    cursor.execute(
        "UPDATE accounts SET balance=balance+%s WHERE account_no=%s",
        (amount, acc)
    )

    conn.commit()
    print("Deposited")

def check_balance():
    acc = int(input("Account No: "))

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no=%s",
        (acc,)
    )

    result = cursor.fetchone()

    if result:
        print("Balance:", result[0])
    else:
        print("Account not found")