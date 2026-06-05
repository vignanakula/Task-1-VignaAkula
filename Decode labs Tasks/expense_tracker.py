total = 0

while True:
    user_input = input("Enter expense amount (or 'quit' to stop): ")

    if user_input.lower() == "quit":
        break

    try:
        new_expense = int(user_input)
        total = total + new_expense
    except ValueError:
        print("Invalid Data")

print("Total Spent:", total) 