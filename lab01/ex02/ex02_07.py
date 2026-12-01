print("Enter lines of text (Enter 'done' to end):")
lines = []
while True:
    line = input()
    if line.lower()=='done':
        break
    lines.append(line)
print("Line of text in uppercase:")
for line in lines:
    print(line.upper())