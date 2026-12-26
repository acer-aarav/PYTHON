from project.expenses.transaction import transaction
from project.expenses.finance import Finance
from project.expenses.store import store
t1 = transaction("food",200,"upi","4-5-2026")
t2 = transaction("travel",400,"cash","8-5-2026")
t3 = transaction("hotel",800,"cash","12-6-2026")
t1.display() 
t2.display()   
t3.display()

f1=Finance()
f1.add_transaction(t1)
f1.add_transaction(t2)
f1.add_transaction(t3)
f1.show_transactions()

s1 = store("trans.csv")
s1.transaction(t1)
s1.transaction(t2)
s1.transaction(t3)
s1.read_transaction()