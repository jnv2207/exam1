import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import csv
import os
from datetime import datetime


class ExpenseTracker:

    def __init__(self, filename="expenses.csv"):
        self.filename = filename
        self.categories = [
            "Food",
            "Transport",
            "Utilities",
            "Entertainment",
            "Shopping",
            "Other"
        ]

        self.expenses = pd.DataFrame(
            columns=["Date", "Amount", "Category", "Description"]
        )

        self.load_expenses()

    def load_expenses(self):
        try:
            if os.path.exists(self.filename):
                self.expenses = pd.read_csv(self.filename)

                self.expenses["Date"] = pd.to_datetime(
                    self.expenses["Date"], errors="coerce"
                )

                self.expenses["Amount"] = pd.to_numeric(
                    self.expenses["Amount"], errors="coerce"
                )

                self.expenses.dropna(inplace=True)

                print("Expenses loaded successfully!")

            else:
                print("CSV file not found. Starting with empty data.")

        except Exception as e:
            print("Error loading expenses:", e)

    def add_expense(self, date, amount, category, description):

        try:
            date = datetime.strptime(date, "%Y-%m-%d")

            amount = float(amount)

            if amount <= 0:
                print("Amount must be greater than zero!")
                return

            if category not in self.categories:
                print("Invalid category!")
                print("Available categories:", self.categories)
                return

            new_expense = {
                "Date": date,
                "Amount": amount,
                "Category": category,
                "Description": description
            }

            self.expenses.loc[len(self.expenses)] = new_expense

            self.expenses.to_csv(self.filename, index=False)

            print("Expense added successfully!")

        except ValueError:
            print("Invalid date or amount! Please try again.")

    def get_summary(self):

        if self.expenses.empty:
            print("No expenses available!")
            return

        total = np.sum(self.expenses["Amount"])
        average = np.mean(self.expenses["Amount"])

        print("\n========== EXPENSE SUMMARY ==========")
        print("Total Expenses:", total)
        print("Average Expense:", average)
        print("Number of Transactions:", len(self.expenses))

        print("\nExpenses by Category:")

        category_total = self.expenses.groupby("Category")["Amount"].sum()

        print(category_total)
    def filter_expenses(self, condition):

        if self.expenses.empty:
            print("No expenses available!")
            return

        filtered_data = self.expenses.query(condition)

        if filtered_data.empty:
            print("No matching expenses found!")
        else:
            print("\n========== FILTERED EXPENSES ==========")
            print(filtered_data)

    def generate_report(self):

        if self.expenses.empty:
            print("No expenses available to generate report!")
            return

        print("\n========== EXPENSE REPORT ==========")

        print("\nTotal Spending:")
        print(self.expenses["Amount"].sum())

        print("\nCategory-wise Spending:")
        print(
            self.expenses.groupby("Category")["Amount"].sum()
        )

        print("\nMonthly Spending:")

        monthly = self.expenses.groupby(
            self.expenses["Date"].dt.to_period("M")
        )["Amount"].sum()

        print(monthly)

        print("\nHighest Expense:")
        print(self.expenses.loc[self.expenses["Amount"].idxmax()])

        print("\nReport generated successfully!")


    def generate_graphs(self):

        if self.expenses.empty:
            print("No data available for graphs!")
            return

        sns.set_theme(style="whitegrid")

        # Prepare data
        category_data = self.expenses.groupby(
            "Category"
        )["Amount"].sum()

        date_data = self.expenses.groupby(
            "Date"
        )["Amount"].sum()

        # Create four graphs
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))

        # 1. Bar Chart
        axes[0, 0].bar(category_data.index, category_data.values)
        axes[0, 0].set_title("Total Expenses by Category")
        axes[0, 0].set_xlabel("Category")
        axes[0, 0].set_ylabel("Amount")
        axes[0, 0].tick_params(axis="x", rotation=30)

        # 2. Line Graph
        axes[0, 1].plot(
            date_data.index, date_data.values, marker="o"
        )
        axes[0, 1].set_title("Spending Trends Over Time")
        axes[0, 1].set_xlabel("Date")
        axes[0, 1].set_ylabel("Amount")
        axes[0, 1].tick_params(axis="x", rotation=30)

        # 3. Pie Chart
        axes[1, 0].pie(
            category_data.values,
            labels=category_data.index,
            autopct="%1.1f%%"
        )
        axes[1, 0].set_title("Spending Distribution")

        # 4. Histogram
        axes[1, 1].hist(self.expenses["Amount"], bins=5)
        axes[1, 1].set_title("Expense Amount Frequency")
        axes[1, 1].set_xlabel("Amount")
        axes[1, 1].set_ylabel("Frequency")

        plt.tight_layout()
        plt.show()

def main():

    tracker = ExpenseTracker()

    while True:

        print("\n================================")
        print("     SMART EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View Expense Summary")
        print("3. Filter Expenses")
        print("4. Generate Expense Report")
        print("5. View Expense Graphs")
        print("6. View All Expenses")
        print("0. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":

            date = input("Enter date (YYYY-MM-DD): ")
            amount = input("Enter amount: ")
            category = input("Enter category: ")
            description = input("Enter description: ")

            tracker.add_expense(
                date, amount, category, description
            )

        elif choice == "2":
            tracker.get_summary()

        elif choice == "3":

            print("1. Filter by Category")
            print("2. Filter by Amount")

            filter_choice = input("Enter choice: ")

            if filter_choice == "1":
                category = input("Enter category: ")
                tracker.filter_expenses(
                    f"Category == '{category}'"
                )

            elif filter_choice == "2":
                amount = input("Enter minimum amount: ")
                tracker.filter_expenses(
                    f"Amount > {amount}"
                )

            else:
                print("Invalid filter choice!")

        elif choice == "4":
            tracker.generate_report()

        elif choice == "5":
            tracker.generate_graphs()

        elif choice == "6":
            print(tracker.expenses)

        elif choice == "0":
            print("Thank you for using Smart Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
