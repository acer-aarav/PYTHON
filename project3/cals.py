import numpy as np
class studentdetail:
    def __init__(self, student_row):
        self.Name = ["Name"]
        self.subject = ["Maths","Physics","comp"]
        self.Attendence = ["Attendence"]

        self.marks = np.array([student_row["Maths"],student_row["Physics"],student_row["comp"]])

        def average():
            return np.average(self.marks)
        def maximum():
            return np.max(self.marks)
        def minimum():
            return np.min(self.marks)
        def mean():
            return np.mean(self.marks)
        def attendence():
            if self.Attendence<75:
                return "bad attendence"
            return " good attendence" 

    def summary(self):
        print(f"{self.name}")
        print(f"averagescore:{self.average():.2f}")
        print(f"mean:{self.mean():.2f}")
        print(f"maximum:{self.maximum():.2f}")
        print(f"minimum:{self.minimum():.2f}")
        print(f"attendence:{self.attendence()}")
