from student import students
from data import load_data, findstudent, addstudent
from project3.cals import studentdetail
from visuasl import plot_student_marks


FILE_PATH = "details.csv"


def main():
    while True:
        print("1.view student details")
        print("2.add new student")
        print("3.student marks")
        print("4.exit")

        choice = input("select any from 1-4: ")

        if choice == "1":

            df = load_data(FILE_PATH)
            if df is None:
                continue

            roll_no = int(input("Enter Roll No: "))
            row = findstudent(df, roll_no)

            if row is not None:
                student_record = students(
                    row["Roll_No"],
                    row["Name"],
                    row["Maths"],
                    row["Physics"],
                    row["comp"],
                    row["Attendance"]
                )
                print(f"\n--- Report Card for {student_record.Name} ({student_record.roll_no}) ---")
                print(f"Total Marks: {student_record.totalmarks()} / 300")
                print(f"Percentage: {student_record.percentage():.2f}%")
                print(f"Grade: {student_record.grade()}")

                student = studentdetail(row)
                student.summary()

        elif choice == "2":
            roll_no = int(input("Enter Roll No: "))
            name = input("Enter Name: ")
            maths = int(input("Enter Maths Marks: "))
            physics = int(input("Enter Physics Marks: "))
            cs = int(input("Enter comp Marks: "))
            attendance = int(input("Enter Attendance (%): "))

            addstudent(FILE_PATH, roll_no, name, maths, physics, cs, attendance)

        elif choice == "3":
            df = load_data(FILE_PATH)
            if df is None:
                continue

            roll_no = int(input("Enter Roll No: "))
            row = findstudent(df, roll_no)

            if row is not None:
                plot_student_marks(row)

        elif choice == "4":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()


