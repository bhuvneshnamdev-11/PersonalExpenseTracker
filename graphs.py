import matplotlib.pyplot as plt
from database import connect_db


# category expense graph
def category_expense_graph():

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type = 'expense'
        GROUP BY category
    """

    cursor.execute(query)
    data = cursor.fetchall()

    if not data:
        print("No expense records found!")
        return

    categories = []
    amounts = []

    for row in data:
        categories.append(row[0])
        amounts.append(float(row[1]))

    plt.pie(amounts, labels=categories, autopct='%1.1f%%')

    plt.title("Category Wise Expenses")

    plt.show()

    cursor.close()
    conn.close()

