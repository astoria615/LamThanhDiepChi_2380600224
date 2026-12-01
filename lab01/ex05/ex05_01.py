# List all permutations of the list [1, 2, 3]
from itertools import permutations

numbers = [1, 2, 3]
all_permutations = list(permutations(numbers))

print("All permutations of", numbers, "are:")
for p in all_permutations:
    print(list(p))
