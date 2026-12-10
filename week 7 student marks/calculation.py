# def calculate_total(marks):
#     return sum(marks)


# def calculate_average(marks):
#     return calculate_total(marks) / len(marks)


# def calculate_grade(average):
#     if average >= 80:
#         return "A"
#     elif average >= 70:
#         return "B"
#     elif average >= 60:
#         return "C"
#     elif average >= 50:
#         return "D"
#     else:
#         return "F"   

    
import math
from validation import validate_marks


# Calculate total
def calculate_total(marks):

    # PRECONDITIONS
    if not validate_marks(marks):
        raise ValueError(
            "Exactly 3 valid subject marks are required."
        )

    total = sum(marks)

    # POSTCONDITION
    if not 0 <= total <= 300:
        raise ValueError("Total marks are incorrect.")

    return total


# Calculate average
def calculate_average(marks):

    # PRECONDITION
    if not validate_marks(marks):
        raise ValueError(
            "Exactly 3 valid subject marks are required."
        )

    average = calculate_total(marks) / len(marks)

    # POSTCONDITION
    if not math.isfinite(average) or not 0 <= average <= 100:
        raise ValueError("Average is incorrect.")

    return average


# Calculate grade
def calculate_grade(average):

    # PRECONDITION
    if isinstance(average, bool) or not isinstance(average, (int, float)):
        raise ValueError("Average must be numeric.")

    if not math.isfinite(average) or not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")

    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    # POSTCONDITION
    if grade not in ["A", "B", "C", "D", "F"]:
        raise ValueError("Invalid grade.")

    return grade
