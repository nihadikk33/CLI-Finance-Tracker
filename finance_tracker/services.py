import os
from .models import ExpenseModels
from .storage import ExpenseStorage 
from datetime import date, datetime

class ExpenseServices():
    def __init__(self, storage: ExpenseStorage):
        self.storage = storage
        
        
    def add_expense(self, description, date, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        
        expenses = self.storage.load_expenses()
        max_id = 0
        for expense in expenses:
            if max_id <= expense.id:
                max_id = expense.id
        new_id = max_id + 1
                
        new_expense = ExpenseModels(
            description=description,
            date=date,
            amount=amount,
            id=new_id
        )
        expenses.append(new_expense)
        self.storage.save_expenses(expenses=expenses)
        return new_expense
        
    
    def delete_expense(self):
        expenses = self.storage.load_expenses()
        self.view_expenses()
        
        try: 
            choose_id = int(input("Write an id for deleting an expense"))
            if choose_id <= 0:
                raise ValueError("Id must be positive")
        except ValueError:
            print("Id must be a number")


        for expense in expenses:
            if expense["id"] == choose_id:
                expenses.remove(expense)
                print(f"Expense with id {expense["id"]} removed")
                break
        else:
            print(f"Expense with this id is not exist")
                

        self.storage.save_expenses(expenses=expenses)
        self.view_expenses()        
        
        
    def view_expenses(self):
        expenses = self.storage.load_expenses()
        for expense in expenses:
            print(expense)
        
        
    def view_sum_of_expenses(self):
        expenses = self.storage.load_expenses()
        summary_of_expenses = 0
        for expense in expenses:
            summary_of_expenses += expense["amount"]
        
        print(summary_of_expenses)
    
    def view_sum_of_expenses_month(self, month):
        if month > 12 or month <= 0:
            raise ValueError("Month is incorrect")
        
        expenses = self.storage.load_expenses()
        summary_of_expenses_month = 0
        for expense in expenses:
            if expense["date"].month == month:
                summary_of_expenses_month += expense["amount"]
        print(f"In {month} yaou spent {summary_of_expenses_month} $")
        
        
    def update_expense(self):
        try:
            expenses = self.storage.load_expenses()
            self.view_expenses()
            choose_id = int(input("Write an id of updating expense"))
            new_description = input("Write a new description of your expense")
            new_amount= int(input("Write a new amount"))
            new_date = input("Write a new date (YYYY-MM-DD)")
            
            for index, expense in expenses:
                if expense["id"] == choose_id:
                    expense[index] = ExpenseModels(
                        description=new_description,
                        date=datetime.date.fromisoformat(new_date),
                        amount=new_amount,
                        id=choose_id
                        print("Expense was updated")
                        break
                    ) 
            else:
                print("Expense was not found")
                
        except ValueError:
            print("Wrong type of value in attributes")
                                  
                    
        self.storage.save_expenses(expenses=expenses)

            