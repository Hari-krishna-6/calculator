name = input("Enter student name: ")

mark1 = float(input("Enter marks for Subject 1 (0-100): "))
mark2 = float(input("Enter marks for Subject 2 (0-100): "))
mark3 = float(input("Enter marks for Subject 3 (0-100): "))

# Validate marks
if (0 <= mark1 <= 100) and (0 <= mark2 <= 100) and (0 <= mark3 <= 100):

    total = mark1 + mark2 + mark3
    percentage = (total / 300) * 100

    if percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

    print("\n", name)
    print("Total:", total, "/300")
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)

else:
    print("Error: Marks should be between 0 and 100.")