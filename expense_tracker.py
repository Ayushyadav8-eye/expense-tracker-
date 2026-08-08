import calendar
import datetime

from expense import expense

def main():
    print(f"Welcome to the Expense Tracker!")
    expense_file_path = "expenses.csv"
    budget = 2000
    # Get user input for expense details
    expense = get_user_expense()

    # write their expense details to a file
    save_expense_to_file(expense, expense_file_path)
    # read file and summarize expenses.
    summarize_expenses(expense_file_path, budget)

def get_user_expense():
    print(f"Enter expense details:")
    expense_name = input("Expense Name: ")
    expense_amount = float(input("Expense Amount: "))
    print(f"you have entered {expense_name},{expense_amount}")

    expense_categories = ["food","home", "work", "fun","misc"]

    while True:
        print("select a category:")
        for i, category_name in enumerate(expense_categories):
            print(f"  {i + 1}. {category_name}")

        value_range =f"[1 -{len(expense_categories)}]"
        selected_index = int(input(f"enter a category number {value_range}: ")) - 1

        if selected_index in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            new_expense = expense(name=expense_name, category=selected_category, amount=expense_amount)
            return new_expense
        else:
            print(f"Invalid category_name selection. Please try again.")
            

        

def save_expense_to_file(expense, file_path,):
    print(f"Saving expense to file: {expense} to {file_path}")
    with open(file_path,"a") as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")


def summarize_expenses(expense_file_path, budget):
    print(f"Summarizing expenses from file: {expense_file_path}")
    expenses = []
    with open(expense_file_path, "r") as f:
        lines = f.readlines()
        for line in lines:
            name, category, amount = line.strip().split(",")
            line_expense = expense(name=name, category=category, amount=float(amount))
            expenses.append(line_expense)

    amount_by_category = {}
    for exp in expenses:
        key = exp.category
        if key in amount_by_category:
            amount_by_category[key] += exp.amount
        else:
            amount_by_category[key] = exp.amount
        
    print("Expense Summary by Category:")
    for key, amount in amount_by_category.items():
        print(f"  {key}: ${amount:.2f}")

    total_spent = sum([x.amount for x in expenses])
    print(f"Total spent: ${total_spent:.2f}")

    remaining_budget = budget - total_spent
    print(f"Remaining budget: ${remaining_budget:.2f}")

    #get the current date
    now = datetime.datetime.now()

    #get the number of days in the current month
    days_in_month = calendar.monthrange(now.year, now.month)[1]

    #calculate the remaining days in the month
    remaining_days = days_in_month - now.day
    print("remaining days in the month:", remaining_days)

    daily_budget = remaining_budget / remaining_days
    print(f"Daily budget for {remaining_days} days: ${daily_budget:.2f}")


                



if __name__ == "__main__":
    main() 