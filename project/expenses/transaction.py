class transaction:
    def __init__(self, category, amount, transactiontypes, date):
        self.category = category
        self.amount = amount
        self.transactiontypes = transactiontypes
        self.date = date

    def display(self):
        print("category:",self.category)
        print("amount:",self.amount)    
        print("transactiontypes:",self.transactiontypes)
        print("date:",self.date)
