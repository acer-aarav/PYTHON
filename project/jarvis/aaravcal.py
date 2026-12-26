import math


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "cannot divide by zero"
        return a / b

    def power(self, a, b):
        return a ** b

    def factorial(self, n):
        if n < 0 or not n.is_integer():
            return "invalid"
        return math.factorial(int(n))


calc = Calculator()

while True:
    print("--------- oops calculator---------")
    print("1.addtion")
    print("2.subtract")
    print("3.multiply")
    print("4.divide")
    print("5.power")
    print("6.factorial")
    print("7.exit")

    choice = input("enter your choice: ")

    if choice == "7":
        print("calculator exit ")
        break

    try:
        if choice == "6":
            a = float(input("enter a number: "))
            result = calc.factorial(a)
        elif choice in ["1", "2", "3", "4", "5"]:
            a = float(input("enter 1st element: "))
            b = float(input("enter 2nd number: "))

            if choice == "1":
                result = calc.add(a, b)
            elif choice == "2":
                result = calc.subtract(a, b)
            elif choice == "3":
                result = calc.multiply(a, b)
            elif choice == "4":
                result = calc.divide(a, b)
            elif choice == "5":
                result = calc.power(a, b)
        else:
            print("invalid choice")
            continue

        print("result:", result)
    except ValueError:
        print("please enter val num")

