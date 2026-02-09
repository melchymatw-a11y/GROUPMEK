from variables import height, weight


def hello_world():
    print("Hello World")
hello_world()

def greetings(name):
    print(f"what's up {name}")
greetings('Dominic')
greetings('Tama')
def intro(lastname,age):
    print(f"My name is {lastname}and I am {age} years old")
intro('Nick',35)
intro('David',20)

def sum(num1,num2):
    total = num1+num2
    print(total)
sum(30,20)

def multiply(num1,num2):
    result = num1*num2
    return result
print(multiply(30,20))
print(multiply(300,5.9))

def check_number(num1):
    if num1 < 0:
        return"The number is negative"
    elif num1 > 0:
        return"The number is positive"
    else:
        return"The number is zero"
print(check_number(0))















