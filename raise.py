#Why Use raise?
#To handle invalid input or state: Validate conditions and stop execution if they’re not met.
#To enforce rules: Like "must not be empty", or "must be in range".
#To make bugs easier to catch: Catch problems earlier with clear error messages.
class NegativeNumberError(Exception):
    pass

def check_positive(number):
    if number < 0:
        raise NegativeNumberError("Negative number is not allowed.")
    return number

check_positive(-5)  # Raises NegativeNumberError
