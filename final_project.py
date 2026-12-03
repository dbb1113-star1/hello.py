# final_project.py

FILENAME = "expenses.txt"

MENU = (
    "1. Add an expense",
    "2. View all expenses",
    "3. Show total and average",
    "4. Show unique categories",
    "5. Save and exit"
)


# Runs the main menu loop and handles user input
def main():
    expenses = []
    choice = ""
    while choice != "5":
        print("\n=== Expense Tracker ===")
        for option in MENU:
            print(option)

        choice = input("Pick an option (1-5): ").strip()

        if choice == "5":
            print("See ya!")
        else:
            print("Option coming soon.")


main()