from database import connect_db
from datetime import date


# add income function 

def add_income():

    print("\n----- ADD INCOME -----")

    # Get income source
    title = input("Enter income source: ")

    if title.strip() == "":
        print("Income source cannot be empty!")
        return

    # Get income amount
    try:
        amount = float(input("Enter income amount: "))

    except ValueError:
        print("Please enter a valid numeric amount!")
        return

    # Check amount
    if amount <= 0:
        print("Income amount must be greater than zero!")
        return

    # Get category
    category = input("Enter category: ")

    if category.strip() == "":
        print("Category cannot be empty!")
        return

    income_date = date.today()

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    query = """
    INSERT INTO transactions (title, amount, type, category, date)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (title, amount, "Income", category, income_date)

    cursor.execute(query, values)
    conn.commit()

    print("Income added successfully!")

    cursor.close()
    conn.close()

# add Expense function

def add_expense():

    print("\n----- ADD EXPENSE -----")

    # Get expense title
    title = input("Enter expense title: ")

    if title.strip() == "":
        print("Expense title cannot be empty!")
        return

    # Get expense amount
    try:
        amount = float(input("Enter expense amount: "))

    except ValueError:
        print("Please enter a valid numeric amount!")
        return

    # Validate amount
    if amount <= 0:
        print("Expense amount must be greater than zero!")
        return

    # Get category
    category = input("Enter expense category: ")

    if category.strip() == "":
        print("Category cannot be empty!")
        return

    expense_date = date.today()

    conn = connect_db()


    if conn is None:
        return

    cursor = conn.cursor()

    query = """
    INSERT INTO transactions (title, amount, type, category, date)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (title, amount, "Expense", category, expense_date)

    cursor.execute(query, values)
    conn.commit()

    print("Expense added successfully!")

    cursor.close()
    conn.close()


# view transaction function
def view_transactions():

    print("\n----- ALL TRANSACTIONS -----")

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    query = "SELECT * FROM transactions"

    cursor.execute(query)

    records = cursor.fetchall()

    if not records:
        print("No transactions found!")

    else:
        print("-" * 85)
        print(f"{'ID':<5} {'TITLE':<20} {'AMOUNT':<12} {'TYPE':<12} {'CATEGORY':<15} {'DATE'}")
        print("-" * 85)

        for row in records:
            print(f"{row[0]:<5} {row[1]:<20} {row[2]:<12} {row[3]:<12} {row[4]:<15} {row[5]}")

        print("-" * 85)

    cursor.close()
    conn.close()

# update transactions
def update_transaction():

    print("\n----- UPDATE TRANSACTION -----")

    transaction_id = int(input("Enter transaction ID to update: "))

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    # Check whether transaction exists
    query = "SELECT * FROM transactions WHERE id = %s"
    cursor.execute(query, (transaction_id,))

    record = cursor.fetchone()

    if record is None:
        print("Transaction not found!")

    else:
        print("\nCurrent Transaction Details:")
        print("Title:", record[1])
        print("Amount:", record[2])
        print("Type:", record[3])
        print("Category:", record[4])

        print("\nEnter New Details:")

        title = input("Enter new title: ")
        amount = float(input("Enter new amount: "))
        category = input("Enter new category: ")

        update_query = """
        UPDATE transactions
        SET title = %s, amount = %s, category = %s
        WHERE id = %s
        """

        values = (title, amount, category, transaction_id)

        cursor.execute(update_query, values)
        conn.commit()

        print("Transaction updated successfully!")

    cursor.close()
    conn.close()

# delete transaction function
def delete_transaction():

    print("\n----- DELETE TRANSACTION -----")

    transaction_id = int(input("Enter transaction ID to delete: "))

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    # Check whether transaction exists
    query = "SELECT * FROM transactions WHERE id = %s"
    cursor.execute(query, (transaction_id,))

    record = cursor.fetchone()

    if record is None:
        print("Transaction not found!")

    else:
        print("\nTransaction Details:")
        print("Title:", record[1])
        print("Amount:", record[2])
        print("Type:", record[3])
        print("Category:", record[4])

        confirm = input("\nAre you sure you want to delete this transaction? (yes/no): ")

        if confirm.lower() == "yes":

            delete_query = "DELETE FROM transactions WHERE id = %s"

            cursor.execute(delete_query, (transaction_id,))
            conn.commit()

            print("Transaction deleted successfully!")

        else:
            print("Deletion cancelled.")

    cursor.close()
    conn.close()

