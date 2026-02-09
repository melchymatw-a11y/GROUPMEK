class Patient:
    def __init__(self,name,gender,age,amount_to_pay):
        self.name = name
        self.gender = gender
        self.age = age
        self.amount_to_pay = amount_to_pay
class Inpatient(Patient):
    def __init__(self,name,gender,age,amount_to_pay,days_admitted):
        super().__init__(name,gender,age,amount_to_pay)
        self.days_admitted = days_admitted

Patient1 = Patient("Patrick","male",25,400)
print(Patient1.name)
patient = Inpatient("Patrick","male",25,400,5)

