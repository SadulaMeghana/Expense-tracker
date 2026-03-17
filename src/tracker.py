from datetime import date  # Used to get today's date.
from tabulate import tabulate # Used to create tables.
# This file contains program features.

def add_expense(expenses: list[dict]) -> None: # Ask user input and add expense.
    """Ask user details and add a new expense dictionary into the list."""
    print("\nAdd a new expense")

    amount_str = input("Amount: ").strip() # Ask amount Example input: 120.50
    category = input("Category: ").strip() #Ask Category (e.g., Food/Travel/Rent/Shopping)
    description = input("Description: ").strip() # Ask description: (e.g., Uber Auto,Lunch, Groceries)

    # Basic validation (beginner-friendly) Validation       the program checks if input is valid.
    if not amount_str: 
        print("❌ Amount cannot be empty.") # Check empty amount
        return

    try:
        amount = float(amount_str) # Convert to float
    except ValueError:
        print("❌ Amount must be a number.")  # Check invalid number 
        return

    if amount <= 0: # Check amount > 0
        print("❌ Amount must be greater than 0.")
        return

    if not category: # Checks Category  Category must not be empty.
        print("❌ Category cannot be empty.")
        return

    expense = { # Create expense dictionary
        "date": str(date.today()),
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense) # Add expense Adds it to the list. 
    print("✅ Expense added successfully!")


def list_expenses(expenses: list[dict]) -> None: # Shows all expenses. 
    """Print all expenses in a table format."""
    print("\nAll expenses")

    if not expenses: # Check if empty: if not expenses
        print("No expenses found yet.")
        return

    rows = []
    for e in expenses:
        rows.append([e["date"], e["amount"], e["category"], e["description"]])  # Build rows:

    print(tabulate(rows, headers=["Date", "Amount", "Category", "Description"], tablefmt="grid")) # Print table:


def show_total(expenses: list[dict]) -> None: # Calculates total spending. 
    """Print total spending."""
    total = 0.0 # initialize: total = 0
    for e in expenses:
        total += float(e["amount"]) # Loop through expenses: 

    print(f"\nTotal spending: ₹{total:.2f}")  # Print: Total spending: ₹350


def show_category_summary(expenses: list[dict]) -> None: # Groups expenses by category.
    """Print spending summary by category."""
    print("\nCategory summary")

    if not expenses:
        print("No expenses found yet.")
        return

    summary = {}  # Create dictionary: summary = {} Example result:{"Food": 300,"Travel": 250}
    for e in expenses:
        cat = e["category"]
        amt = float(e["amount"])
        summary[cat] = summary.get(cat, 0.0) + amt # Loop expenses: summary[cat] = summary.get(cat, 0) + amt 
        # Add amount to category.
# Print table:
#  Category | Total
#  Food     | ₹300
#  Travel   | ₹250
    rows = []
    for cat, amt in summary.items():
        rows.append([cat, f"₹{amt:.2f}"])

    print(tabulate(rows, headers=["Category", "Total"], tablefmt="grid"))