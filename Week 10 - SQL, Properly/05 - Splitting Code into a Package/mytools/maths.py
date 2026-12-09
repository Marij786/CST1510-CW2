def average(numbers):
    numbers = list(numbers)
    if not numbers:
        raise ValueError('average needs at least one number')
    return sum(numbers) / len(numbers)
