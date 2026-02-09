try:
    age = int(input("Enter your age: "))
    print(19/age)
except ValueError:
    print("You have to enter an integer")
except ZeroDivisionError:
    print("You can't divide by zero")




