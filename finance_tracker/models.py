from datetime import date, datetime

class ExpenseModels():
    def __init__(self, description: str, date: date, amount: int, id: int):
        self.description = description
        self.date = date
        self.amount = amount
        self.id = id
        