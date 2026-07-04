# Expense Tracker

total = 0
count = 0

while True:
    user_input = input("Enter an expense valur (or type '0' to stop): ")

    if user_input.lower() == "0":
        break

    try:
        expense = float(user_input)
        if expense < 0:
            print("Expense value cannot be negative. Try again.")
            continue
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    total += expense
    count += 1
    print(f"Added: {expense} | Total Spent: {total}")

print("\n Final Summary :")
print(f"\nTotal Transactions: {count}")
print(f"Total Spent: {total}")