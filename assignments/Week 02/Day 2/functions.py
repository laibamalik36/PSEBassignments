# Function that prints a message (like greet)
def show_summary_header(person):
    print(f"\n=== Daily Budget Summary for {person} ===")


# Function that calculates and returns a value (like add)
def calculate_remaining_budget(monthly_budget, food_spent, travel_spent):
    total_spent = food_spent + travel_spent
    return monthly_budget - total_spent


# Daily life usage
budget = 15000
food = 4200
travel = 1800

remaining = calculate_remaining_budget(budget, food, travel)

show_summary_header("Sara")
print(f"Monthly Budget : Rs. {budget}")
print(f"Total Spent    : Rs. {food + travel}")
print(f"Remaining      : Rs. {remaining}")