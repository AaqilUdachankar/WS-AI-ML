def second_largest(numbers):
    largest = numbers[0]
    second = None

    for num in numbers:
        if num > largest:
            second = largest
            largest = num

        elif num != largest:
            if second is None or num > second:
                second = num

    return second


numbers = [10, 25, 40, 15, 30]

print("Second largest number:", second_largest(numbers))