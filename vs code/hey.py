def calculate_bmi(weight, height):
    bmi = weight / height**2
    return bmi

w= float(input("Enter your weight in kg: "))
h = float(input("Enter your height in meters: "))
bmi = calculate_bmi(w, h)
print("The BMI is:", round(bmi, 1))