class students:
    def __init__(self, roll_no, Name, Maths, Physics, comp, Attendance):
        self.roll_no = roll_no
        self.Name = Name
        self.Maths = Maths
        self.Physics = Physics
        self.comp = comp
        self.Attendance = Attendance

    def totalmarks(self):
        return sum((self.Maths, self.Physics, self.comp))

    def percentage(self, mark=300):
        return self.totalmarks() / mark * 100

    pct = percentage

    def grade(self):
        pct = self.percentage()
        if pct >= 85:
            return "A"
        if pct >= 70:
            return "B"
        if pct >= 50:
            return "C"
        return "you are fail"





    