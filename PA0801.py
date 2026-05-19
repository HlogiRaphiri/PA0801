# PA0801 - Increment a variable by 1 using n = n + 1

# 1.1 Increment a variable by 1 using n = n + 1 : Provide python 3 code for a function that takes a list of numbers as an argument, and uses a while loop to round all of the numbers in the list to the nearest 10.

def round_to_nearest_10(numbers):
    i = 0

    while i < len(numbers):
        remainder = numbers[i] % 10

        if remainder < 5:
            numbers[i] = numbers[i] - remainder
        else:
            numbers[i] = numbers[i] + (10 - remainder)

        i = i + 1  # increment by 1

    return numbers

# Example
print(round_to_nearest_10([11, 14, 16, 23, 29, 37]))

#1.2  Provide python 3 code for a function that takes a list of numbers as an argument, and uses a while loop to increment numbers that are less than 40 by 2, then returns a tuple (list, n) of the new list with incremented values, and the number of elements in that new list that are less than 50.
    
def increment_and_count(numbers):
    new_list = []
    n = 0
    while n < len(numbers):
        if numbers[n] < 40:
            new_list.append(numbers[n] + 2)
        else:
            new_list.append(numbers[n])
        n = n + 1

    count = 0
    n = 0
    while n < len(new_list):
        if new_list[n] < 50:
            count = count + 1
        n = n + 1

    return (new_list, count)
nums = [35, 42, 28, 55, 39, 61, 47]
result = increment_and_count(nums)
print(result)