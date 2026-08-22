
import random
# # Exercise11.1
# def sumColumn(m, columnIndex):
#     """Returns the sum of all elements in a specified column."""
#     total = 0
#     for row in m:
#         total += row[columnIndex]
#     return total

# def main():
#     rows = 3
#     columns = 4
    
#     matrix = []
    
#     for i in range(rows):
#         line = input(f"Enter a {rows}-by-{columns} matrix row for row {i}: ")
#         row_data = [float(x) for x in line.split()]
#         matrix.append(row_data)
        
#     for j in range(columns):
#         print(f"Sum of the elements for column {j} is {sumColumn(matrix, j)}")

# if __name__ == "__main__":
#     main()
# # Exercise12.2
# def sumMajorDiagonal(m):
#     total = 0
#     for i  in range(len(m)):
#         total =+ m[i][i]
#     return total
# matrix = []
# for i in range(4):
#     row = input(f"Enter a 4-by-4 matrix row for row {i} : ").split()
    # matrix.append([float(x) for x in row])
# print(f"Sum of the elements in the major diagonal is {sumMajorDiagonal(matrix)}")

# # Exercise11.3
# def main():
#     # Students' answers
#     answers = [
#         ['A', 'B', 'A', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
#         ['D', 'B', 'A', 'B', 'C', 'A', 'E', 'E', 'A', 'D'],
#         ['E', 'D', 'D', 'A', 'C', 'B', 'E', 'E', 'A', 'D'],
#         ['C', 'B', 'A', 'E', 'D', 'C', 'E', 'E', 'A', 'D'],
#         ['A', 'B', 'D', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
#         ['B', 'B', 'E', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
#         ['B', 'B', 'A', 'C', 'C', 'D', 'E', 'E', 'A', 'D'],
#         ['E', 'B', 'E', 'C', 'C', 'D', 'E', 'E', 'A', 'D']
#     ]
#     keys = ['D', 'B', 'D', 'C', 'C', 'D', 'A', 'E', 'A', 'D']

#     student_results = []
    
#     for i in range(len(answers)):
#         correct_count = 0
#         for j in range(len(answers[i])):
#             if answers[i][j] == keys[j]:
#                 correct_count += 1
    
#         student_results.append([correct_count, i])
#     student_results.sort()

#     for result in student_results:
#         print(f"Student {result[1]} correct count is {result[0]}")

# main()

# # Exercise11.4
# def compute_hours(data):
#     totals = []
#     for i in range(len(data)):
#         total_hours = sum(data[i])
#         totals.append((i, total_hours))
#         totals.sort(key=lambda x: x[1], reverse=True)
        
#         for emp_id, total in totals:
#             print(f"Employee {emp_id}: {total}")

# hours_table = [
#     [2,4,3,4,5,8,8],
#     [7,3,4,3,3,4,4],
#     [3,3,4,3,3,2,2],
#     [9,3,4,7,3,4,1],
#     [3,5,4,3,6,3,8],
#     [3,4,4,6,3,4,4],
#     [3,7,4,8,3,8,4],
#     [6,3,5,9,2,7,9]
# ]

# compute_hours(hours_table)

# #Exercise11.5
# print("11.5 : Algebra : add two matrices")


# def addMatrix(a, b):
#     c = []
#     for i in range(len(a)):
#         row = []
#         for j in range(len(a[0])):
#             row.append(a[i][j] + b[i][j])
#         c.append(row)
#     return c


# def main():
#     a = []
#     b = []
#     for i in range(3):
#         firstMatrix = list(
#             map(float, input("Enter matrix 1 ( 3 at a time): ").split()))
#         a.append(firstMatrix)
#     for j in range(3):
#         secondMatrix = list(
#             map(float, input("Enter matrix 2 ( 3 at a time): ").split()))
#         b.append(secondMatrix)
#     sumTwoMatrix = addMatrix(a, b)
#     print("The matrices are added as follows: ")
#     rows = len(a)
#     middle = rows // 2
#     for i in range(len(a)):
#         for val in a[i]:
#             print(f"{val:6.1f}", end=" ")
#         if i == middle:
#             print(" + ", end="")
#         else:
#             print("   ", end="")
#         for val in b[i]:
#             print(f"{val:6.1f}", end=" ")
#         if i == middle:
#             print(" = ", end="")
#         else:
#             print("   ", end="")
#         for val in sumTwoMatrix[i]:
#             print(f"{val:6.1f}", end=" ")
#         print()


# main()

# # Exercise11.6
# def multipyMatrix(a,b):
#     c = [[0,0,0], [0,0,0],[0,0,0]]
#     for i in range(3):
#         for j in range(3):
#             for k in range(3):
#                 c[i][j] += a[i][k] * b [k][j]

#     return c

# def get_matrix_input(name):
#     s = input(f"Enter {name}: ")
#     items = [float(x) for x in s.split()]
#     return[items[0:3], items[3:6], items[6:9]]
# m1 = get_matrix_input("matrix1")
# m2 = get_matrix_input("matrix2")
# result = multipyMatrix(m1,m2)
# print("The multiplication of the matrix is:")
# for row in result:
#     print(" ".join(f"{round(val, 1):>5}"for val in row))

# # Exercise11.7
# def distance(p1, p2):
#     return math.sqrt((p2[0]-p1[0]**2 + (p2[1]-p1[1]**2 + (p2[2]-p1[2]**2))))

# def findNearestPoints(points):
#     p1, p2 = 0, 1 
#     shortest_distance = distance(points[p1], points[p2])

#     for i in range(len(points)):
#         for j in range(i + 1, len(points)):
#             d = distance(points[i], points[j])
#             if d < shortest_distance:
#                 shortest_distance = d
#                 p1, p2 = i, j
#     return p1, p2
# points = [
#     [-1, 0 ,3],[-1,-1,-1],[4,1,1],[2,0.5,9],
#     [3.5,2,-1],[3,1.5,3],[-1.5,4,2],[5.5, 4, -0.5]
# ]

# p1, p2 = findNearestPoints(points)
# print(f"The closest points are {points[p1]} and {points[p2]}")

# # Exercise11.8
# def findAllNearestPoints(points):
#     shortest_distance = distance(points[0], points[1])
#     closest_pairs = []

#     for i in range(len(points)):
#         for j in range(i + 1, len(points)):
#             d = distance(points[i], points[j])
            
#             if d < shortest_distance:
#                 shortest_distance = d
#                 closest_pairs = [[i, j]] # Start fresh with the new shortest
#             elif d == shortest_distance:
#                 closest_pairs.append([i, j]) # Add another pair with the same distance
                
#     return closest_pairs

# pairs = findAllNearestPoints(points)
# print("The closest pairs are:")
# for p1, p2 in pairs:
#     print(f"{points[p1]} and {points[p2]}")

# # Exercise11.12
# def main():

#     rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]
    
#     brackets = [
#         [8350, 33950, 82250, 171550, 372950],
#         [16700, 67900, 137050, 208850, 372950], 
#         [8350, 33950, 68525, 104425, 186475], 
#         [11950, 45500, 117450, 190200, 372950] 
#     ]
#     status = int(input("(0-single, 1-married jointly, 2-married separately, 3-head of household) Enter status: "))
#     income = float(input("Enter the taxable income: "))

#     current_brackets = brackets[status]
#     tax = 0

#     if income <= current_brackets[0]:
#         tax = income * rates[0]
#     else:
#         tax = current_brackets[0] * rates[0]

#         for i in range(1, len(current_brackets)):
#             if income > current_brackets[i]:
#                 tax += (current_brackets[i] - current_brackets[i-1]) * rates[i]
#             else:
#                 tax += (income - current_brackets[i-1]) * rates[i]
#                 break
        
#         if income > current_brackets[4]:
#             tax += (income - current_brackets[4]) * rates[5]

#     print(f"Tax is {tax:.2f}")

# if __name__ == "__main__":
#     main()

# #Exercise 11.15
# print("11.15 : Geometry: Same line? ")
# def sameLine(points):
#     x1, y1 = points[0]
#     x2, y2 = points[1]
#     for x, y in points[2:]:
#         if (x2 - x1)*(y - y1 ) != (y2 - y1)*(x - x1):
#             return False
#     return True
# def main():

#     fivePoints = list(map(float, input("Enter five points: ").split()))
#     points = [(fivePoints[i], fivePoints[i+1]) for i in range(0, 10, 2)]
#     if sameLine(points):
#         print("The five points are on the same line")
#     else:
#         print("The five points are not on the same line")
# main()  

#Exercise 11.18
print("11.18 : Shuffle rows")
def shuffle(m):
    random.shuffle(m)
    return m 
def main():
    mm =  [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]]
    shuff = shuffle(mm)
    print(shuff)
main()

#Exercise 11.29
print("11.29: Identical Lists")
def equals(m1, m2):
    m1.sort()
    m2.sort()
    return m1, m2
def main():
    m129 = list(map(float, input("Enter m1: ").split()))
    m229 = list(map(float, input("Enter m2: ").split()))
    result29 = equals(m129, m229)
    if m129 == m229:
        print("The two lists are identical")
    else:
        print( "The two lists are not identical")
main()