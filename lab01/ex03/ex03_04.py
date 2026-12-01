# Access the first and last elements of a tuple
def get_first_and_last(tuple_data):
    first_element = tuple_data[0]
    last_element = tuple_data[-1]
    return first_element, last_element


input_values = input("Enter a tuple of numbers, separated by commas (e.g. 1,2,3): ")
my_tuple = tuple(int(x) for x in input_values.replace(' ', '').split(','))

first, last = get_first_and_last(my_tuple)

print("Tuple:", my_tuple)
print("First element:", first)
print("Last element:", last)
