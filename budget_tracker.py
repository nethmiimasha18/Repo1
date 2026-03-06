
def get_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount >= 0:
                return amount
            else:
                print("Error: Amount cannot be negative.")
        except ValueError:
            print("Error: Please enter a valid number.")

def main():
    print("--- Monthly Budget Tracker ---")
    
    total_budget = get_amount("Enter your total monthly budget (LKR): ")
    
    expenses = []
    for i in range(1, 4):
        expenses.append(get_amount(f"Enter expense {i} (LKR): "))
    
    total_expenses = sum(expenses)
    remaining_balance = total_budget - total_expenses
    
    print("\n" + "-"*30)
    print(f"Total Budget:     {total_budget:,.2f} LKR")
    print(f"Total Expenses:   {total_expenses:,.2f} LKR")
    print(f"Remaining Balance: {remaining_balance:,.2f} LKR")
    
    if remaining_balance < 500:
        print("Warning: Low balance")
    print("-"*30)

    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
