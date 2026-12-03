# Store the menu options in a tuple so they stay fixed
menu = (
    "1. Add an expense",
    "2. View all expenses",
    "3. Show total and average",
    "4. Show unique categories",
    "5. Save and exit"
)


# Loads saved expenses from expenses.txt into a list of dictionaries
def load_expenses(filename):
    expense_list = []
    # Open in a+ mode so the file gets created if it doesn't exist yet
    f = open(filename, "a+")
    f.seek(0)

    for line in f:
        line = line.strip()
        if line != "":
            parts = line.split("|")
            if len(parts) == 3:
                record = {
                    "item": parts[0],
                    "category": parts[1],
                    "amount": float(parts[2])
                }
                expense_list.append(record)

    f.close()
    return expense_list


# Saves all expenses from the list into expenses.txt and returns how many were saved
def save_expenses(filename, expense_list):
    f = open(filename, "w")
    saved = 0

    for exp in expense_list:
        f.write(exp["item"] + "|" + exp["category"] + "|" + str(exp["amount"]) + "\n")
        saved = saved + 1

    f.close()
    return saved


# Builds and returns a dictionary for a single expense
def make_expense(item, category, amount):
    expense = {
        "item": item,
        "category": category,
        "amount": amount
    }
    return expense


# Loops through all expenses and returns the total amount spent
def get_total(expense_list):
    total = 0.0
    for exp in expense_list:
        total = total + exp["amount"]
    return total


# Calculates and returns the average cost per expense
def get_average(expense_list):
    if len(expense_list) == 0:
        return 0.0
    total = get_total(expense_list)
    return total / len(expense_list)


# Returns a set of all unique categories the user has entered
def get_categories(expense_list):
    unique_cats = set()
    for exp in expense_list:
        unique_cats.add(exp["category"])
    return unique_cats


# Prints out each option from the menu tuple
def show_menu(menu_tuple):
    print("\n=== Personal Expense Tracker ===")
    for option in menu_tuple:
        print(option)


# Main function that runs the menu loop and handles user input
def main():
    filename = "expenses.txt"
    expenses = load_expenses(filename)
    print("Welcome! Loaded", len(expenses), "previous expense(s).")

    choice = ""
    while choice != "5":
        show_menu(menu)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            item = input("What did you buy? ").strip()
            category = input("What category is it? ").strip()
            amount_input = input("How much did it cost? $").strip()

            # Make sure fields aren't empty and don't contain the | separator
            if item == "" or category == "":
                print("Item and category cannot be empty.")
            elif "|" in item or "|" in category:
                print("Please do not use the '|' character.")
            elif amount_input.replace(".", "", 1).isdigit():
                amount = float(amount_input)
                if amount <= 0:
                    print("Amount must be greater than 0.")
                else:
                    new_exp = make_expense(item, category, amount)
                    expenses.append(new_exp)
                    print("Added:", item)
            else:
                print("Invalid amount. Please enter a positive number.")

        elif choice == "2":
            if len(expenses) == 0:
                print("No expenses saved yet.")
            else:
                print("\n--- Your Expenses ---")
                num = 1
                for exp in expenses:
                    print(num, "-", exp["item"], "[" + exp["category"] + "]: $", round(exp["amount"], 2))
                    num = num + 1

        elif choice == "3":
            total = get_total(expenses)
            avg = get_average(expenses)
            print("\n--- Expense Summary ---")
            print("Total spent: $", round(total, 2))
            print("Average expense: $", round(avg, 2))
            print("Number of expenses:", len(expenses))

        elif choice == "4":
            cats = get_categories(expenses)
            if len(cats) == 0:
                print("No categories yet.")
            else:
                print("\nCategories used (" + str(len(cats)) + "):")
                for c in cats:
                    print("*", c)

        elif choice == "5":
            count = save_expenses(filename, expenses)
            print("Saved", count, "expense(s). Goodbye!")

        else:
            print("Invalid option. Please type 1, 2, 3, 4, or 5.")


main()