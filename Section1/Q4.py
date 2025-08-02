def findTrace(matrix):
    row = len(matrix)
    trace = 0
    for i in range(0, row):
        trace += matrix[i][i]
    return trace


matrix = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
print(findTrace(matrix))
