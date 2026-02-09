class Student:
    def __init__(self,name,gender,age,fee_paid):
        self.name = name
        self.gender = gender
        self.age = age
        self.fee_paid = fee_paid
    def fee_balance(self,total_amount):
        return 50000-self.fee_paid
    def paid_rate(self,total_amount):
        return (self.fee_paid/total_amount)*100

student1 = Student("Lin",'M',18,25000)
print(student1.fee_balance())
print(student1.name)
print(student1.gender)
print(student1.paid_rate(50000))

student2 = Student("David",'M',18,20000)
print(student2.fee_balance())
print(student2.name)
print(student2.gender)

student3 = Student("Mary",'F',19,5000)
print(student3.fee_balance())
print(student3.name)
print(student3.gender)



