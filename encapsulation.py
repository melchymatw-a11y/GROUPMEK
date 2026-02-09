class Student:
    def __init__(self,name,marks):
        self.name = name
        self.__marks = marks #private
    def set_marks(self,marks):
        self.__marks = marks
        return marks
student1 = Student("Kick","70")
print(student1.set_marks(90)  )
student1 =Student("Peter",80)
# student1.marks = 90
# print(student1.marks)