from datetime import datetime

class Transaction:
    def __init__(self, amount, category, t_type):
        self.amount = amount
        self.category = category
        self.type = t_type  # 'income' або 'expense'
        self.date = datetime.now()


transactions = []