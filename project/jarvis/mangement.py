
class student:
    student_list = []

    def __init__(self, name, age, grade, roll):
        self.name = name
        self.roll = roll
        self.age = age
        self.grade = grade


def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    grade = int(input("Enter student grade: "))
    roll = input("Enter student roll number: ")

    new_student = student(name, age, grade, roll)
    student.student_list.append(new_student)

    print(f"Student {name} added successfully.")


def update_rollstudent():
    roll = input("Enter student roll number to update: ")

    for record in student.student_list:
        if record.roll == roll:
            record.name = input("Enter new name: ")
            record.age = int(input("Enter new age: "))
            record.grade = int(input("Enter new grade: "))

            print(f"Student {roll} updated successfully.")
            return

    print(f"Student with roll number {roll} not found.")


def find_student_by_roll(roll):
    for record in student.student_list:
        if record.roll == roll:
            return record

    return None


def show_all_students():
    if not student.student_list:
        print("No students found.")
        return

    for record in student.student_list:
        print(f"Name: {record.name}")
        print(f"Age: {record.age}")
        print(f"Grade: {record.grade}")
        print(f"Roll Number: {record.roll}")


def update_student():
    mark = input("Enter student roll number to update: ")

    record = find_student_by_roll(mark)

    if record:
        record.name = input("Enter new name: ")
        record.age = int(input("Enter new age: "))
        record.grade = int(input("Enter new grade: "))

        print(f"Student {mark} updated successfully.")
    else:
        print("Student not found.")


def menu():
    while True:
        print("\n------STUDENT MANAGEMENT SYSTEM------")
        print("1. View the student full details")
        print("2. Add Student")
        print("3. View Students")
        print("4. Update Student")
        print("5. Exit")

        choice = input("Enter your choice(1-5): ")

        if choice == '1':
            roll = input("Enter student roll number: ")
            record = find_student_by_roll(roll)

            if record:
                print(f"Name: {record.name}")
                print(f"Age: {record.age}")
                print(f"Grade: {record.grade}")
                print(f"Roll Number: {record.roll}")
            else:
                print("Student not found.")

        elif choice == '2':
            add_student()

        elif choice == '3':
            show_all_students()

        elif choice == '4':
            update_student()

        elif choice == '5':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    menu()
