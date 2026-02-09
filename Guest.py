class Guest:
    def __init__(self,name,gender,room_type,bill_amount):
        self.name = name
        self.gender = gender
        self.room_type = room_type
        self.bill_amount = bill_amount
guest1 = Guest("Patrick","male",25,400)
print(guest1.name,guest1.gender,guest1.room_type,guest1.bill_amount)
class regular_guest(Guest):
    def __init__(self, name, gender, room_type, bill_amount):
        super().__init__(name, gender, room_type, bill_amount)

    def __init__(self,name,gender,room_type,bill_amount,days_booked):
        super().__init__(self,name,gender,room_type,bill_amount,)
        self.days_booked = days_booked




