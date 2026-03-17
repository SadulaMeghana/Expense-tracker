from storage import load_expenses, save_expenses
from tracker import add_expense, list_expenses, show_total, show_category_summary
# This file runs the whole program.

def show_menu() -> None: # Displays menu. Example: 
    # 1) Add Expense
    # 2) View All Expenses
    # 3) Total Spending
    # 4) Category Summary
    # 5) Save & Exit
    print("\n==============================")
    print(" Personal Expense Tracker")
    print("==============================")
    print("1) Add Expense")
    print("2) View All Expenses")
    print("3) Total Spending")
    print("4) Category Summary")
    print("5) Save & Exit")
    print("==============================")


def main() -> None: # This is the main function. 
    expenses = load_expenses() # Load expenses, Reads JSON file.

    while True: # Infinite loop while True Program keeps running.
        show_menu()
        choice = input().strip() # Step 3 — User choice "Choose an option (1-5): " Ex : 1
                                # Step 4 — Execute action If user chooses: 1 → add_expense
 #   2 → list_expenses
 #   3 → show_total
 #   4 → category summary
        if choice == "1": 
            add_expense(expenses)

        elif choice == "2":
            list_expenses(expenses)

        elif choice == "3":
            show_total(expenses)

        elif choice == "4":
            show_category_summary(expenses)

        elif choice == "5":
            save_expenses(expenses)  # Step 5 — Exit If user chooses: save_expenses(expenses) and exit program.
            print("✅ Saved. Bye!")
            break

        else:
            print("❌ Invalid choice. Please select 1-5.") # Invalid input Ex: 9 


if __name__ == "__main__":
    main() # Run main, Run program when file executed. 