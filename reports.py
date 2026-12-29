
from database import connect_db

# calculate balance function 
def calculate_balance():

    print("\n----- TOTAL BALANCE -----")

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    # Calculate total income
    income_query = """
    SELECT SUM(amount)
    FROM transactions
    WHERE type = 'Income'
    """

    cursor.execute(income_query)
    total_income = cursor.fetchone()[0]

    # Calculate total expenses
    expense_query = """
    SELECT SUM(amount)
    FROM transactions
    WHERE type = 'Expense'
    """

    cursor.execute(expense_query)
    total_expense = cursor.fetchone()[0]

    # Handle empty table or no matching records
    if total_income is None:
        total_income = 0

    if total_expense is None:
        total_expense = 0

    # Calculate remaining balance
    balance = total_income - total_expense

    print("Total Income:", total_income)
    print("Total Expenses:", total_expense)
    print("Available Balance:", balance)

    cursor.close()
    conn.close()

# category summary function
def category_summary():

    print("\n----- CATEGORY-WISE EXPENSE SUMMARY -----")

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    query = """
    SELECT category, SUM(amount)
    FROM transactions
    WHERE type = 'Expense'
    GROUP BY category
    """

    cursor.execute(query)

    records = cursor.fetchall()

    if not records:
        print("No expense records found!")

    else:
        print("-" * 45)
        print(f"{'CATEGORY':<25} {'TOTAL EXPENSE':>15}")
        print("-" * 45)

        for row in records:
            print(f"{row[0]:<25} {row[1]:>15.2f}")

        print("-" * 45)

    cursor.close()
    conn.close()

# monthly report function 
def monthly_report():

    print("\n----- MONTHLY REPORT -----")

    month = int(input("Enter month (1-12): "))
    year = int(input("Enter year (e.g. 2026): "))

    if month < 1 or month > 12:
        print("Invalid month! Please enter between 1 and 12.")
        return

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    # Calculate monthly income
    income_query = """
    SELECT SUM(amount)
    FROM transactions
    WHERE type = 'Income'
    AND MONTH(date) = %s
    AND YEAR(date) = %s
    """

    cursor.execute(income_query, (month, year))
    total_income = cursor.fetchone()[0]

    # Calculate monthly expenses
    expense_query = """
    SELECT SUM(amount)
    FROM transactions
    WHERE type = 'Expense'
    AND MONTH(date) = %s
    AND YEAR(date) = %s
    """

    cursor.execute(expense_query, (month, year))
    total_expense = cursor.fetchone()[0]

    if total_income is None:
        total_income = 0

    if total_expense is None:
        total_expense = 0

    balance = total_income - total_expense

    print("\n----- REPORT SUMMARY -----")
    print("Month:", month)
    print("Year:", year)
    print("Total Income:", total_income)
    print("Total Expenses:", total_expense)
    print("Monthly Balance:", balance)

    cursor.close()
    conn.close()
