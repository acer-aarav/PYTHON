room_rent=int(input("enter your monthly room rent::"))
food_rent=int(input("enter your monthly food rent::"))
electricity_rent=int(input("enter your monthly electricity unit used::"))
charges_per_unit=int(input("enter your monthly electricity charges per unit::"))
total_person=int(input("enter how many people living"))
total_bill=electricity_rent*charges_per_unit
total_expense=room_rent+food_rent+total_bill
per_person_expense=total_expense/total_person
print("Total expense:", total_expense)
print("Per person expense:", per_person_expense)