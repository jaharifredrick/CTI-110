# jahari fredrick
# november 3, 2026
# P1HW2
# figure out expenses and the remaining budget.

#  Display the programs purpose. 
print("this program calculates and displays travel expenses")
print()


# get the budget and destination.
budget = float(input("Enter budget:"))
print()
destination = input("Enter your destination")
print()

# collect the three travel expenses.
gas = float(input("how much will you need to spend on gas"))
print()
hotel = float(input("how much will the hotel cost? "))
print()
food = float(input("how much would you need for food?"))


# add them and subtract from the budget
total_expenses = gas + hotel + food
remaining_balance = budget - total_expenses

# Display the travel expense summary.
print()
print("---------travel Expenses---------")
print("Location:", destination)
print("Initial Budget:", budget)
print()
print("fuel:",gas)
print("Accommodation:", hotel)
print("food:", food)
print()
print("remaining Balance:", remaining_balance)