from db import cursor, conn

def create_account():
    name = input("Name: ")
    phone = input("Phone: ")
    balance = float(input("Initial Balance: "))

    cursor.execute(
        "INSERT INTO accounts(name, phone, balance) VALUES(%s,%s,%s)",
        (name, phone, balance)
    )

    conn.commit()
    print("Account Created")