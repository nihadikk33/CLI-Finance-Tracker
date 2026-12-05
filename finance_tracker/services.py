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
        