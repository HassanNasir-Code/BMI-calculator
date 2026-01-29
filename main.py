
weight = int(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))

def calculate_bmi(weight, height):
    return weight / (height ** 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"

bmi = calculate_bmi(weight, height)
print(f"Your BMI is: {bmi:.2f}")    

category = bmi_category(bmi)
