import csv


class store:
    def __init__(self, filename):
        self.filename = filename

    def transaction(self, transaction):
        with open(self.filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                transaction.category,
                transaction.amount,
                transaction.transactiontypes,
                transaction.date
            ])

    def read_transaction(self):
        with open(self.filename,"r") as file :
            reader = csv.reader(file)
            for row in reader:
                print(row)