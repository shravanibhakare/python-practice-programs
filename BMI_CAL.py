def convert_to_meters(h):
	return h*0.3048
def calculate_bmi(weight, height):
    """
    Calculate and return the BMI using the formula:
    BMI = weight (kg) / (height (m) * height (m))
    """
    bmi = weight / (height ** 2)
    return bmi

def bmi_category(bmi):
    """
    Determine the BMI category based on the BMI value.
    """
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"

# Input from the user
weight = float(input("Enter your weight in kilograms (kg): "))
height = float(input("Enter your height in feet: "))
h = convert_to_meters(height)
# Calculate BMI and determine category
bmi = calculate_bmi(weight, h)
category = bmi_category(bmi)

# Display the result
print(f"\nYour BMI is: {bmi:.2f}")
print(f"You are categorized as: {category}")

