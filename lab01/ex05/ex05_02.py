# Calculate the sum of positive and negative integers found in a string
# Example: "-100#^sdfkj8902w3ir021@swf-20"
#   -> Positive value: 9046 (100 + 8902 + 3 + 21 + 20)
#   -> Negative value: -120 (-100 + -20)
import re

text = input("Enter a string: ")

# Find every integer, with an optional leading minus sign
numbers = re.findall(r'-?\d+', text)

positive_sum = sum(abs(int(n)) for n in numbers)
negative_sum = sum(int(n) for n in numbers if n.startswith('-'))

print("Positive value:", positive_sum)
print("Negative value:", negative_sum)
