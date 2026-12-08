from .services import ExpenseServices


class ExpenseCli():
    
    def __init__(self, services: ExpenseServices):
        self.services = services
    
    @staticmethod
    def show_menu():
        print("""
            Hi im a finance tracker.
            ==============================
                       Commands:
            ------------------------------
            1) help - show commands
            2) get_all_expenses - view all expenses
            3) update_exp - update an expense
            4) delete_expense - remove an expense
            5) add_exp - add an expense
            6) get_total_expenses - view sum of expenses
            7) get_total_for_month - view sum of expenses in a month   
            8) quit - stop the proqram
            -------------------------------
            Write an command >> (command)
            ================================
              """)
        
    def run(self):
        commands = {
            "help": self.show_menu,
            "get_all_expenses": self.services.view_expenses,
            "update_exp": self.services.update_expense,
            "delete_expense": self.services.delete_expense,
            "add_exp": self.services.add_expense,
            "get_total_expenses": self.services.view_sum_of_expenses,
            "get_total_for_month": self.services.view_sum_of_expenses_month            
        }
        
        is_running = True
        while is_running:
            choice = input(">>").lower().strip()
            try:
                if choice in commands:
                    commands[choice]()
                elif choice == "quit":
                    is_running = False
                else:
                    print("Command is not exist")
            except ValueError as e:
                print(e)
            except KeyError as e:
                print(e)
                
                