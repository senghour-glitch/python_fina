# def getMatrix():
#     matrix = []
#     rows = eval(input("Enter rows: "))
#     clos = eval(input("Enter clos: "))
#     for row in range(row):
#         matrix.append([])
#         for clo in range(clo):
#             val = eval(input("Value : "))
#             matrix[row].append(val)
#         return matrix
# def accumulate(m):
#     total =0
#     for row in m:
#         total += sum(row)
#     return total
# import random

# matrix = [[random.randint(0,99) 
#            for _ in range(4)] 
#            for _ in range(4)]
# print(" 4*4 Random Matrix ")
# for row in matrix:
#     print("  ".join(f"{num:2}" for num in row))

# print("\n Row Sums ")
# for i, row in enumerate(matrix):
#     row_sum = sum(row)
#     print(f"Row {i + 1} sum: {row_sum}")
# import random
# matrix = []
# for i in range(4):
#     row = []
#     for j in range(4):
#         row.append(random.randint(0,99))
#         matrix.append(row)
#     print(row)
# for k in enumerate(matrix):
#     row_sum = sum(row)
#     print(f"{row_sum}")
matrix = []
matrix.append(3*[1])
