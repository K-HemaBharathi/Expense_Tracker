expenses = []

while True:

    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add Expense
    if choice == "1":

        category = input("Enter category: ")
        amount = int(input("Enter amount: "))

        expenses.append((category, amount))

        print("Expense Added Successfully!")

    # View Expenses
    elif choice == "2":

        if len(expenses) == 0:
            print("No expenses added.")

        else:
            print("\n----- Expense List -----")

            for item in expenses:
                print(item[0], ":", item[1])

    # Show Total
    elif choice == "3":

        total = 0

        for item in expenses:
            total += item[1]

        print("Total Expense:", total)

    # Exit Program
    elif choice == "4":

        print("Program Closed")
        break

    # Invalid Choice
    else:
        print("Invalid Choice. Try Again.")