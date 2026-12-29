# Main menu 
from expense import add_income,add_expense,view_transactions,update_transaction,delete_transaction
from reports import calculate_balance,category_summary,monthly_report
from graphs import category_expense_graph
print("----------------------------------------")
print("       PERSONAL EXPENSE TRACKRT         ")
print("----------------------------------------")

def main_menu():

    print("1. Add Income")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. Update Transaction")
    print("5. Delete Transaction")
    print("6. View Total Balance")
    print("7. Category-wise Expense with graph")
    print("8. Monthly Report")
    print("9. Exit")

   
while True:
        
    main_menu()
    choice = input("Enter your choice form above features: ")
    if choice == "1":
        print("Add income is selected")
        add_income()
    elif choice == "2":
        print("Add Expense is selected")
        add_expense()
    elif choice == "3":
        print("view transaction selected")
        view_transactions()
    elif choice == "4":
        print("update transaction selected")
        update_transaction()
    elif choice == "5":
        print("Delete transaction is selected")
        delete_transaction()
    elif choice == "6":
        print("view total balance is selected")
        calculate_balance()
    elif choice == "7":
        print("category-wise expense is selected")
        category_summary()
        category_expense_graph()
    elif choice == "8":
        print("Monthly report is selected")
        monthly_report()
    elif choice == "9":
        print("Thank you for using Personal Expense Tracker!")
        break
    else:
        print("Invalid choice! Try Again")
    