# Delete an element from a dictionary by a given key
def remove_item(dictionary, key):
    if key in dictionary:
        del dictionary[key]
        return True
    else:
        return False


my_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
print("Original dictionary:", my_dict)

key_to_delete = input("Enter the key to delete: ")

if remove_item(my_dict, key_to_delete):
    print("Item removed. Dictionary now:", my_dict)
else:
    print("Key not found in the dictionary.")
