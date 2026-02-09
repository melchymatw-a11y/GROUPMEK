# lists
fruits = ["apple", "banana", "cherry"]
print(fruits)
print(fruits[0])
print(fruits[1])
print(fruits[2])
# tuples
cars =('toyota','audi','BMW')
print(cars)
print(cars[0])
print(cars[1])
print(cars[2])
# sets
employees ={'Mike','Lin','Oliver'}
print(employees)
if 'Mike' in employees:
    print("Mike")
if 'Mike' in employees:
    print("Lin")
if 'Isaac' in employees:
    print("Isaac")
else:
    print("not an employee")
# dictionary
patient = {
    'Name':'John',
    'Age':18,
    'Gender':"male"}
print(patient)
if 'Name' in patient:
    print(patient['Name'])