import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_FILE = "expenses.csv"

# Create CSV if not exists
if not os.path.exists(DATA_FILE):
    pd.DataFrame(columns=["Date", "Category", "Amount", "Description"]).to_csv(DATA_FILE, index=False)

# Add expense
def add_expense(date, category, amount, description=""):
    try:
        df = pd.read_csv(DATA_FILE)
        new_row = {"Date": date, "Category": category, "Amount": float(amount), "Description": description}
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(DATA_FILE, index=False)
        print("✅ Expense added successfully!")
    except ValueError:
        print("❌ Invalid amount value entered!")
    except Exception as e:
        print(f"❌ Error: {e}")

# View all expenses
def view_expenses():
    df = pd.read_csv(DATA_FILE)
    if df.empty:
        print("No expenses recorded yet.")
    else:
        print(df)

# Monthly summary
def monthly_summary():
    df = pd.read_csv(DATA_FILE)
    if df.empty:
        print("No data yet.")
        return
    try:
        df["Date"] = pd.to_datetime(df["Date"])
        df["Month"] = df["Date"].dt.to_period("M")
        summary = df.groupby(["Month", "Category"])["Amount"].sum().reset_index()
        print(summary)
    except Exception as e:
        print(f"❌ Error: {e}")

# Plot expenses by category
def plot_expenses():
    df = pd.read_csv(DATA_FILE)
    if df.empty:
        print("No data yet.")
        return
    category_summary = df.groupby("Category")["Amount"].sum()
    category_summary.plot(kind="pie", autopct="%1.1f%%", figsize=(6,6))
    plt.title("Spending by Category")
    plt.ylabel("")
    plt.show()

# --- Menu ---
def menu():
    while True:
        print("\n💰 Personal Finance Manager")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Plot Expenses")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category: ")
            amount = input("Enter amount: ")
            description = input("Enter description (optional): ")
            add_expense(date, category, amount, description)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            monthly_summary()

        elif choice == "4":
            plot_expenses()

        elif choice == "5":
            print("👋 Exiting...")
            break

        else:
            print("❌ Invalid option!")

# Corrected block for entry point
if __name__ == "__main__":
    menu()
