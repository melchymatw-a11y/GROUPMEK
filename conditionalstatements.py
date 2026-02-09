age = float(input("What is your age?"))
if age >= 4:
    print("You are legible to start schooling")
else:
    print("You are not legible to start schooling")

# input from user
temperature = float(input("What is the current temperature in degrees celsius?"))
if temperature >= 30:
    print("It is a hot day")
else:
    print("It is a cool day")

Age = float(input("What is your age?"))
if Age >= 18:
    print("Your are legible to vote")
else:
    print("Not above 18")

score = float(input("What is your score?"))
if score >= 80 and score <= 100:
    print("You have grade A")
elif score >= 65 and score <= 79:
    print("You have grade B")
elif score >= 50 and score <= 64:
    print("You have grade C")
elif score >= 30 and score <= 49:
    print("You have grade D")
elif score >= 00 and score <= 29:
    print("You have grade E")
else:
    print("please enter a number between 0 and 100")


weight = float(input("What is your weight in kilograms?"))
height = float(input("What is your heigh in meters?"))
bmi = weight / (height * height)
if bmi < 18.5:
    print("You are underweight")
elif bmi  >= 18.5 and bmi <= 24.9:
    print("You have a normal weight")
elif bmi >= 25 and bmi <= 29.9:
    print("You are over weight")
elif bmi >= 30:
    print("You are Obese")
