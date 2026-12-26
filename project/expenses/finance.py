class Finance:

    def __init__(self):
        self.transactions = []

    def add_transaction(self, data):
        self.transactions.append(data)

    def show_transactions(self):
        for t in self.transactions:
            t.display()
            print("----------------")