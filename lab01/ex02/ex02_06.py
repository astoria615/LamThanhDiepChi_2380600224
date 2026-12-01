input_str = input("Enter number of rows, columns: ")
dimension = [int(x) for x in input_str.split(',')]
rows = dimension[0]
cols = dimension[1]

multilist = [[0 for _ in range(cols)] for _ in range(rows)]

for i in range(rows):
    for j in range(cols):
        multilist[i][j] = i * j

print(multilist)