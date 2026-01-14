def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    total = 0
    for num in numbers:
        total += num
    # Bug: Division by zero - no check for empty list
    average = total / len(numbers)
    return average


def find_maximum(numbers):
    """Find the maximum value in a list."""
    max_value = 0  # Bug: Assumes all numbers are positive
    for num in numbers:
        if num > max_value:
            max_value = num
    return max_value


if __name__ == "__main__":
    # Test cases that will expose the bugs
    print("Testing calculate_average:")
    print(calculate_average([1, 2, 3, 4, 5]))  # This works
    # print(calculate_average([]))  # This will crash - division by zero

    print("\nTesting find_maximum:")
    print(find_maximum([1, 5, 3, 9, 2]))  # This works
    print(find_maximum([-5, -2, -10]))  # Bug: Returns 0 instead of -2
