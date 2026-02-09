class Car:
    def __init__(self,make,model,price):
        self.make = make
        self.model = model
        self.price = price
    def price_with_tax(self, tax_percentage):
            return self.price + (tax_percentage*self.price)
car1 = Car("Ford","Mustang",6000)
print(car1.price_with_tax(0.3))





