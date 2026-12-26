class student:
    def __init__(self,student_id,name,department,year):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.year = year
    def display_info(self):
        print("student id",self.student_id)
        print("name",self.name)
        print("department",self.department)
        print("year",self.year)

student1 = student(74503,'AARAV','IT',2)
student2 = student(25304,'arv','CSE',3)
student1.display_info()
print("---------------------")
student2.display_info()