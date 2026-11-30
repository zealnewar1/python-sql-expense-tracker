from database import (
    create_table,
    add_expense,
    view_expenses,
    search_expenses,
    update_expense,
    delete_expense,
    total_expenses,
    category_summary
)
from datetime import datetime

create_table()

while True:

    print("\n---Personal Expense Tracker---")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expenses")
    print("4. Update Expense")
    print("5. Delete Expense")
    print("6. View Total Expenses")
    print("7. Category wise Summary")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        try:                #try attempts to execute code
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero")
                continue

        except ValueError:      #except handles an error if something goes wrong, ValuError happens when a value cannot be converted into requested
            print("Please enter a valid number ")
            continue            #continue skips the remaining statements and starts the next loop iteration


        category = input("Enter category: ")

        #lets add category.strip() to prevent empty expense entries
        if not category.strip(): #strip() removes unnecessary spaces, if not checks whether the category is empty
            print("Category cannot be empty")
            continue

        description = input("Enter description: ")
        #lets add description.strip() to prevent users from adding an expense without a description
        if not description.strip():
            print("Description cannot be empty")
            continue

        date = input("Enter date (yyyy-mm-dd): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")     #strptime() checks whether the entered date matches the required format and represents a valid calender date.
        except ValueError:
            print("Invalid date format. Please use yyyy-mm-dd")
            continue

        add_expense(amount, category, description, date)

    elif choice == "2":

        view_expenses()

    elif choice == "3":

        category = input("Enter a category to search: ")
        search_expenses(category)

    elif choice == "4":

        try:
            expense_id = int(input("Enter expense id: "))
        except ValueError:
            print("Please enter a valid Expense ID")
            continue

        #validate the new amount when updating an expense
        #this will prevent negative, xero and non-numeric amounts
        try:
            new_amount = float(input("Enter new amount: "))

            if new_amount <= 0:
                print("Amount must be greater than zero")
                continue

        except ValueError:
            print("Please enter a valid number")
            continue

        update_expense(expense_id, new_amount)

    elif choice == "5":

        try:
            expense_id = int(input("enter expense id to delete: "))
        except ValueError:
            print("Please enter a valid expense id to delete")
            continue


        delete_expense(expense_id)

    elif choice == "6":

        total_expenses()

    elif choice == "7":

        category_summary()

    elif choice == "8":

        print("Thank you for using expense tracker")
        break

    else: 

        print("Invalid choice. Please try harder again. ")
        