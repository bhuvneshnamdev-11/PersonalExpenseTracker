import streamlit as st
from database import connect_db

def get_dashboard_data():

    conn = connect_db()

    if conn is None:
        return 0, 0, 0

    cursor = conn.cursor()

    query = """
    SELECT
        SUM(CASE WHEN type = 'Income' THEN amount ELSE 0 END),
        SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END)
    FROM transactions
    """

    cursor.execute(query)

    result = cursor.fetchone()

    total_income = result[0] or 0
    total_expense = result[1] or 0

    balance = total_income - total_expense

    cursor.close()
    conn.close()

    return total_income, total_expense, balance

# Page configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Application title
st.title("💰 Personal Expense Tracker")

st.write(
    "Manage your income and expenses easily."
)

st.divider()

# Sidebar navigation
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select an option",
    [
        "Dashboard",
        "Add Income",
        "Add Expense",
        "Transactions",
        "Reports",
        "Graph Analysis"
    ]
)

# Display selected page

if menu == "Dashboard":

    st.header("📊 Dashboard")

    total_income, total_expense, balance = get_dashboard_data()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Total Income",
            value=f"₹{total_income:,.2f}"
        )

    with col2:
        st.metric(
            label="Total Expenses",
            value=f"₹{total_expense:,.2f}"
        )

    with col3:
        st.metric(
            label="Available Balance",
            value=f"₹{balance:,.2f}"
        )



elif menu == "Add Income":

    st.header("💰 Add Income")

    with st.form("income_form"):

        title = st.text_input("Income Source")

        amount = st.number_input(
            "Income Amount (₹)",
            min_value=0.0,
            step=100.0
        )

        category = st.selectbox(
            "Category",
            ["Personal", "Salary", "Freelancing",
             "Business", "Scholarship", "Other"]
        )

        submit = st.form_submit_button("Add Income")

        if submit:

            if title.strip() == "":
                st.error("Please enter income source!")

            elif amount <= 0:
                st.error("Amount must be greater than zero!")

            else:

                conn = connect_db()

                if conn is not None:

                    cursor = conn.cursor()

                    query = """
                    INSERT INTO transactions
                    (title, amount, type, category, date)
                    VALUES (%s, %s, %s, %s, %s)
                    """

                    from datetime import date

                    values = (
                        title,
                        amount,
                        "Income",
                        category,
                        date.today()
                    )

                    cursor.execute(query, values)
                    conn.commit()

                    cursor.close()
                    conn.close()

                    st.success("Income added successfully! 🎉")



elif menu == "Add Expense":

    st.header("💸 Add Expense")

    with st.form("expense_form"):

        title = st.text_input("Expense Title")

        amount = st.number_input(
            "Expense Amount (₹)",
            min_value=0.0,
            step=50.0
        )

        category = st.selectbox(
            "Expense Category",
            [
                "Food",
                "Travel",
                "Education",
                "Shopping",
                "Entertainment",
                "Utilities",
                "Health",
                "Other"
            ]
        )

        submit = st.form_submit_button("Add Expense")

        if submit:

            if title.strip() == "":
                st.error("Please enter expense title!")

            elif amount <= 0:
                st.error("Amount must be greater than zero!")

            else:

                conn = connect_db()

                if conn is not None:

                    cursor = conn.cursor()

                    query = """
                    INSERT INTO transactions
                    (title, amount, type, category, date)
                    VALUES (%s, %s, %s, %s, %s)
                    """

                    from datetime import date

                    values = (
                        title,
                        amount,
                        "Expense",
                        category,
                        date.today()
                    )

                    cursor.execute(query, values)
                    conn.commit()

                    cursor.close()
                    conn.close()

                    st.success("Expense added successfully! 🎉")



elif menu == "Transactions":

    st.header("📋 All Transactions")

    conn = connect_db()

    if conn is not None:

        cursor = conn.cursor()

        query = """
        SELECT id, title, amount, type, category, date
        FROM transactions
        ORDER BY date DESC, id DESC
        """

        cursor.execute(query)

        records = cursor.fetchall()

        cursor.close()
        conn.close()

        if records:

            import pandas as pd

            df = pd.DataFrame(
                records,
                columns=[
                    "ID",
                    "Title",
                    "Amount",
                    "Type",
                    "Category",
                    "Date"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            st.subheader("✏️ Update Transaction")

            transaction_id = st.number_input(
                "Enter Transaction ID to Update",
                min_value=1,
                step=1,
                key="update_id"
            )

            with st.form("update_form"):

                new_title = st.text_input("New Title")
                new_amount = st.number_input(
                    "New Amount",
                    min_value=0.01,
                    step=50.0
                )

                new_category = st.text_input("New Category")

                update_btn = st.form_submit_button(
                    "Update Transaction"
                )

                if update_btn:

                    conn = connect_db()

                    if conn is not None:

                        cursor = conn.cursor()

                        query = """
                        UPDATE transactions
                        SET title = %s,
                            amount = %s,
                            category = %s
                        WHERE id = %s
                        """

                        values = (
                            new_title,
                            new_amount,
                            new_category,
                            transaction_id
                        )

                        cursor.execute(query, values)
                        conn.commit()

                        if cursor.rowcount > 0:
                            st.success("Transaction updated successfully!")
                        else:
                            st.warning("Transaction ID not found!")

                        cursor.close()
                        conn.close()

                        st.rerun()
            
            st.divider()

            st.subheader("🗑️ Delete Transaction")

            delete_id = st.number_input(
                "Enter Transaction ID to Delete",
                min_value=1,
                step=1,
                key="delete_id"
            )

            if st.button("Delete Transaction"):

                conn = connect_db()

                if conn is not None:

                    cursor = conn.cursor()

                    query = """
                    DELETE FROM transactions
                    WHERE id = %s
                    """

                    cursor.execute(query, (delete_id,))
                    conn.commit()

                    if cursor.rowcount > 0:
                        st.success("Transaction deleted successfully!")
                    else:
                        st.warning("Transaction ID not found!")

                    cursor.close()
                    conn.close()

                    st.rerun()

        else:
            st.info("No transactions found!")



elif menu == "Reports":

    st.header("📊 Financial Reports")

    st.subheader("Category-wise Expense Summary")

    conn = connect_db()

    if conn is not None:

        cursor = conn.cursor()

        query = """
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type = 'Expense'
        GROUP BY category
        """

        cursor.execute(query)

        records = cursor.fetchall()


        if records:

            import pandas as pd

            df = pd.DataFrame(
                records,
                columns=["Category", "Total Expense"]
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.bar_chart(
                df.set_index("Category")
            )

        st.divider()

        st.subheader("📅 Monthly Financial Report")

        col1, col2 = st.columns(2)

        with col1:
            month = st.selectbox(
                "Select Month",
                list(range(1, 13)),
                index=11
            )

        with col2:
            year = st.number_input(
                "Select Year",
                min_value=2020,
                max_value=2100,
                value=2026,
                step=1
            )

        if st.button("Generate Monthly Report"):

            query = """
            SELECT
                SUM(CASE WHEN type = 'Income'
                    THEN amount ELSE 0 END),
                SUM(CASE WHEN type = 'Expense'
                    THEN amount ELSE 0 END)
            FROM transactions
            WHERE MONTH(date) = %s
            AND YEAR(date) = %s
            """

            cursor.execute(query, (month, year))

            result = cursor.fetchone()

            monthly_income = result[0] or 0
            monthly_expense = result[1] or 0

            monthly_balance = monthly_income - monthly_expense

            st.write(f"Report for {month}/{year}")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Monthly Income",
                f"₹{monthly_income:,.2f}"
            )

            c2.metric(
                "Monthly Expenses",
                f"₹{monthly_expense:,.2f}"
            )

            c3.metric(
                "Monthly Balance",
                f"₹{monthly_balance:,.2f}"
            )

        cursor.close()
        conn.close()
    else:
        st.info("No expense records found!")

elif menu == "Graph Analysis":

    st.header("📈 Graph Analysis")

    st.write(
        "Visualize your income and expenses "
        "through graphical representations."
    )

    st.divider()

    # Graph selection
    graph_type = st.selectbox(
        "Select Graph Type",
        [
            "Monthly Expense Analysis",
            "Category-wise Expense Analysis",
            "Income vs Expense Analysis"
        ]
    )

    conn = connect_db()

    if conn is not None:

        cursor = conn.cursor()

        if graph_type == "Monthly Expense Analysis":

            st.subheader("Monthly Expense Analysis")

            query = """
            SELECT MONTH(date), SUM(amount)
            FROM transactions
            WHERE type = 'Expense'
            AND YEAR(date) = YEAR(CURDATE())
            GROUP BY MONTH(date)
            ORDER BY MONTH(date)
            """

            cursor.execute(query)
            records = cursor.fetchall()

            if records:

                import pandas as pd

                months = [
                    "January", "February", "March",
                    "April", "May", "June",
                    "July", "August", "September",
                    "October", "November", "December"
                ]

                df = pd.DataFrame(
                    records,
                    columns=["Month Number", "Expense"]
                )

                df["Month"] = df["Month Number"].apply(
                    lambda x: months[x - 1]
                )

                df = df.set_index("Month")

                st.bar_chart(df["Expense"])

            else:
                st.info("No expense data available!")

        elif graph_type == "Category-wise Expense Analysis":

            st.subheader("Category-wise Expenses")

            query = """
            SELECT category, SUM(amount)
            FROM transactions
            WHERE type = 'Expense'
            GROUP BY category
            """

            cursor.execute(query)
            records = cursor.fetchall()

            if records:

                import pandas as pd

                df = pd.DataFrame(
                    records,
                    columns=["Category", "Expense"]
                )

                df = df.set_index("Category")

                st.bar_chart(df["Expense"])

            else:
                st.info("No expense data available!")

        elif graph_type == "Income vs Expense Analysis":

            st.subheader("Income vs Expense")

            query = """
            SELECT type, SUM(amount)
            FROM transactions
            GROUP BY type
            """

            cursor.execute(query)
            records = cursor.fetchall()

            if records:

                import pandas as pd

                df = pd.DataFrame(
                    records,
                    columns=["Type", "Amount"]
                )

                df = df.set_index("Type")

                st.bar_chart(df["Amount"])

            else:
                st.info("No transaction data available!")

        cursor.close()
        conn.close()
