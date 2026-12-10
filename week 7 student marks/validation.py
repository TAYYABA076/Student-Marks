# def validate_mark(mark):
#     """Validates if the mark is between 0 and 100."""
#     return 0 <= mark <= 100




import math

# Validate student name
def validate_name(name):

    if not isinstance(name, str):
        return False

    return bool(name.strip())


# Validate one subject mark
def validate_mark(mark):

    if isinstance(mark, bool):
        return False

    if not isinstance(mark, (int, float)):
        return False

    if not math.isfinite(mark):
        return False

    return 0 <= mark <= 100


# Validate all three subject marks
def validate_marks(marks):

    if not isinstance(marks, (list, tuple)):
        return False

    if len(marks) != 3:
        return False

    for mark in marks:
        if not validate_mark(mark):
            return False

    return True

