# from validation import validate_mark
# from calculation import calculate_total, calculate_average, calculate_grade
# from display import display_result


# def main():
#     name = input("Enter student name: ")
#     marks = []

#     for i in range(3):
#         mark = float(input(f"Enter marks for subject {i + 1}: "))

#         while not validate_mark(mark):
#             print("Invalid marks. Enter 0-100.")
#             mark = float(input(f"Enter marks for subject {i + 1}: "))

#         marks.append(mark)

#     total = calculate_total(marks)
#     average = calculate_average(marks)
#     grade = calculate_grade(average)

#     display_result(name, total, average, grade)


# main()



from validation import validate_mark, validate_name
from calculation import (
    calculate_total,
    calculate_average,
    calculate_grade
)
from display import display_result


# Get valid student name
def get_student_name():

    while True:
        name = input("Enter student name: ")

        if validate_name(name):
            return name.strip()

        print("Invalid name. Name cannot be empty.")


# Get valid subject marks
def get_subject_mark(subject_number):

    while True:

        try:
            mark = float(
                input(f"Enter marks for subject {subject_number}: ")
            )

            if validate_mark(mark):
                return mark

            print("Invalid marks. Enter a value between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")


# Main application
def main():

    try:
        name = get_student_name()

        marks = []

        for i in range(3):
            mark = get_subject_mark(i + 1)
            marks.append(mark)

        total = calculate_total(marks)
        average = calculate_average(marks)
        grade = calculate_grade(average)

        display_result(name, total, average, grade)

    except ValueError as error:
        print("Application Error:", error)


if __name__ == "__main__":
    main()
