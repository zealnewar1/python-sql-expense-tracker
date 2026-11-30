import sqlite3  #this allows py to communicate with an SQLite database
from datetime import datetime  #enter dates in correct format

def connect_db():
    connection = sqlite3.connect("expense.db") #connect to the database, this opens the database.if it doesnt exist, SQLite creates it
    return connection

#create table
def create_table():
    connection = connect_db()
    cursor = connection.cursor() #create a cursor: A cursor allows py to execute SQL commands

        #create a table named expenses
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses(  
            id INTEGER PRIMARY KEY,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            date TEXT NOT NULL
        )
    """)

    #commit() saves databse changes. close() closes the connection
    connection.commit()
    connection.close()


#add expenses
def add_expense(amount, category, description, date):
    connection = connect_db()
    cursor = connection.cursor()

    #add new record and ? represents a placeholder for a value
    cursor.execute("""
        INSERT INTO expenses (amount, category, description, date)
        VALUES (?, ?, ?, ?)
    """, (amount, category, description, date))
        
    connection.commit()
    connection.close()

    print("Expense added Successfully")


#to view all expenses
def view_expenses():
    connection = connect_db()
    cursor = connection.cursor()
                                    #order by date- sorts expenses according to their date
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC") #DESC- displays the newest dates first, and ASC- displays the oldest dates first

    records = cursor.fetchall() #collects all records

    #lets replace this loop with if conditions for better output 
    # for expense in records: #this loop goes through each expenses record and prints it seperately
       # print(expense)

    if not records:
        print("No expenses found")
    else:
        print("\n---ALL EXPENSES---")

        for expense in records:     #goes through each expense one by one
            print("--------------------------")
            print("ID: ", expense[0])           
            print("Amount: RS ", expense[1])
            print("Category: ", expense[2])
            print("Description: ", expense[3])
            print("Date: ", expense[4])

    connection.close()

#to view a category of a column
#search expenses by category
def search_expenses(category):
    connection = connect_db()
    cursor = connection.cursor()
                        #lets make some changes in the select * , so that the code can ignore upper case and lowercase differences
    cursor.execute(
        "SELECT * FROM expenses WHERE LOWER(category) = LOWER(?)",
        (category,)  # why "," because py needs a tuple containing one item. without the comma,(category) is simply the value inside a parentheses, not a tuple.

    )

    records = cursor.fetchall()

    for expenses in records:
        print(expenses)

    connection.close()


# Delete expenses by ID
def delete_expense(expense_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit() # after deleting a record it saves the changes

    if cursor.rowcount > 0: #cursor.rowcount tells you how many rows were affected by the last sql operation
        print("Expense deleted successfully")
    else:
        print("not data found with this ID")

    connection.close() 

#calculate total expenses
def total_expenses():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses") #SUM(amount) Adds all the numbers in the amount collumn.
                                #or 0 displays rs 0 instead of none when there are no expenses
    total = cursor.fetchone()[0] or 0 # fetchhone() it retrives just one row

    print("Total Expenses: RS", total)

    connection.close()

#Calculate expenses by category
def category_summary():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    records = cursor.fetchall()

    print("\nExpense summary: ")

    for category, total in records:  #category stores the category name and total stores the calculated amount
        print(category, ":", total)

    connection.close()

#Updat ean existing expense
def update_expense(expense_id, new_amount):  # we have two placeholder (expense_id , new_amount) because we need two values
    connection = connect_db()
    cursor = connection.cursor()
                            #SET specify the new value 
    cursor.execute("""
        UPDATE expenses
        SET amount = ?             
        WHERE id = ?
    """, (new_amount, expense_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("Expense updated successfully")
    else:
        print("no expense found with that id")

    connection.close()


#main application menu

create_table()

