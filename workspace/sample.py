def calculate_average(numbers):
    if not numbers:  # check for empty list
        return 0  # or raise an exception
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

def find_max(numbers):
    if not numbers:  # check for empty list
        return None  # or raise an exception
    max_val = numbers[0]  # initialize with the first number
    for n in numbers:
        if n > max_val:
            max_val = n
    return max_val