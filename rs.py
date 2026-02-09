
def calculate_bmi(height,weight):
    return weight /(height*height)
    return result
print(calculate_bmi(3,46))
if calculate_bmi(30,29) < 18.5:
    print("underweight")
if calculate_bmi(30,29) > 18.5 and calculate_bmi(30,29) < 24.9:
    print("normalweight")
if calculate_bmi(30,29) > 25 and calculate_bmi(30,29) < 29.9 :
    print("overweight")
if calculate_bmi(30,29) > 30:
    print("obese")



