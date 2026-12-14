
# ==========================================
#           ADVANCED BMI CALCULATOR
# ==========================================

print("=" * 50)
print("           WELCOME TO BMI CALCULATOR")
print("=" * 50)


# Function to display introduction
def welcome_message():
    print("\nThis program calculates your Body Mass Index.")
    print("BMI helps you understand your weight category.")
    print("-" * 50)


# Function to get valid weight
def get_weight():
    while True:
        try:
            weight = float(input("\nEnter your weight in kilograms: "))

            if weight <= 0:
                print("Error! Weight must be greater than zero.")
            elif weight > 500:
                print("Please enter a realistic weight.")
            else:
                return weight

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# Function to get valid height
def get_height():
    while True:
        try:
            height = float(input("Enter your height in meters: "))

            if height <= 0:
                print("Error! Height must be greater than zero.")
            elif height > 3:
                print("Please enter height in meters.")
            else:
                return height

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# Function to calculate BMI
def calculate_bmi(weight, height):
    bmi = weight / (height * height)
    return bmi


# Function to identify BMI category
def get_category(bmi):

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal Weight"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obese"


# Function to display health suggestions
def health_suggestions(bmi):

    print("\nHEALTH SUGGESTIONS")
    print("-" * 50)

    if bmi < 18.5:
        print("1. Consider discussing your weight with a healthcare professional.")
        print("2. Focus on balanced and nutritious meals.")
        print("3. Include healthy protein sources in your diet.")

    elif bmi < 25:
        print("1. Maintain a balanced diet.")
        print("2. Exercise regularly.")
        print("3. Maintain healthy sleeping habits.")

    elif bmi < 30:
        print("1. Consider regular physical activity.")
        print("2. Choose balanced and nutritious meals.")
        print("3. Consult a healthcare professional for guidance.")

    else:
        print("1. Consider seeking professional health advice.")
        print("2. Focus on sustainable lifestyle changes.")
        print("3. Discuss a suitable activity and nutrition plan with a professional.")


# Function to display BMI result
def display_result(weight, height, bmi):

    category = get_category(bmi)

    print("\n" + "=" * 50)
    print("               BMI REPORT")
    print("=" * 50)

    print("Weight       :", weight, "kg")
    print("Height       :", height, "meters")
    print("BMI Value    :", round(bmi, 2))
    print("BMI Category :", category)

    print("=" * 50)

    health_suggestions(bmi)


# Main function
def main():

    welcome_message()

    while True:

        weight = get_weight()

        height = get_height()

        bmi = calculate_bmi(weight, height)

        display_result(weight, height, bmi)

        choice = input(
            "\nDo you want to calculate BMI again? (yes/no): "
        ).strip().lower()

        if choice != "yes":
            print("\nThank you for using BMI Calculator!")
            print("Have a healthy day!")
            break


# Program execution starts here
if __name__ == "__main__":
    main()

