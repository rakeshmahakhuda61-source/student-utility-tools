class StudentExpenseTracker:
    def __init__(self, monthly_budget):
        self.budget = monthly_budget
        self.expenses = []

    def add_expense(self, category, amount):
        self.expenses.append({"category": category, "amount": amount})
        print(f"Added: {category} - ₹{amount}")

    def show_summary(self):
        total_spent = sum(item["amount"] for item in self.expenses)
        remaining = self.budget - total_spent
        print("\n--- Monthly Budget Summary ---")
        print(f"Total Budget: ₹{self.budget}")
        print(f"Total Spent : ₹{total_spent}")
        print(f"Remaining   : ₹{remaining}")

if __name__ == "__main__":
    tracker = StudentExpenseTracker(5000)
    tracker.add_expense("Books & Stationery", 650)
    tracker.add_expense("Canteen & Snacks", 420)
    tracker.add_expense("Internet & Recharge", 299)
    tracker.show_summary()
  
