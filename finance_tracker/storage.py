import json
import os
from .models import ExpenseModels
from datetime import date, datetime

#save_expenses()
#load_expenses()


class ExpenseStorage():
    
    def __init__(self, path: str):
        self.path = path
    
    @staticmethod
    def to_dict(expense: ExpenseModels):
        return {
            "id": expense.id,
            "amount": expense.amount,
            "date": expense.date.isoformat(),
            "description": expense.description
        }
    
    @staticmethod
    def from_dict(data: dict) -> ExpenseModels:
        return ExpenseModels(
            id=data["id"],
            amount=data["amount"],
            date=date.fromisoformat(data["date"]),
            description=data["description"]
        )
    
    def save_expenses(self, expenses):
        data = []
        for expense in expenses:
            data.append(self.to_dict(expense))
            
        
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
            
    def load_expenses(self):
        expenses = []
        
        if not os.path.exists(self.path):
            return []
            
        with open(self.path, "r", encoding="utf-8") as file:
            data = json.load(file)
        
        for item in data:
            expenses.append(self.from_dict(data=item))
        return expenses
            