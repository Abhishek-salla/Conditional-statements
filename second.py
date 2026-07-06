#Grade Calculator Using Function
# Function to calculate letter grade

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

# User Input
marks = float(input("Enter your percentage: "))

grade = calculate_grade(marks)

print("Your Grade is:", grade)