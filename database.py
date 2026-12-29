import mysql.connector
def connect_db():
    try:
        conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            database = "Personal_Exp_Tracker",
        )
    except mysql.connector.DatabaseError as e:
        print(e)
    except:
        print("error into connection database function ")
    finally:
        if conn.is_connected():
            print("connected")
        else:
            print("not connected")
    return conn

connect_db()

def create_table():

    conn = connect_db()

    cursor = conn.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS transactions (
        id INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(100) NOT NULL,
        amount DECIMAL(10,2) NOT NULL,
        type VARCHAR(20) NOT NULL,
        category VARCHAR(50) NOT NULL,
        date DATE NOT NULL
    )
    """

    cursor.execute(query)

    conn.commit()

    print("Transactions table created successfully!")

    cursor.close()
    conn.close()

create_table()
