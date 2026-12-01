# Calculate the sum of all even numbers in a list
def sum_even_numbers(lst):
    total = 0
    for num in lst:
        if num % 2 == 0:
            total += num
    return total


input_list = input("Enter a list of numbers, separated by commas: ")
numbers = list(map(int, input_list.split(',')))

result = sum_even_numbers(numbers)
print("Sum of even numbers in the list:", result)
