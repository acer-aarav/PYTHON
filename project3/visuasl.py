import matplotlib.pyplot as plt

def plot_student_marks(student_row):
    subjects = ["Maths", "Physics", "comp"]
    marks = [student_row["Maths"], student_row["Physics"], student_row["comp"]]

    plt.bar(subjects, marks, color=['green', 'blue', 'red'])
    plt.title("student_details")
    plt.xlabel("subject")
    plt.ylabel("marks")
    plt.ylim(0, 100)
    plt.show()



