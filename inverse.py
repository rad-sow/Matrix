from matrix import *

# A = Matrix(3, 3, [
#     [2, -1, 0],
#     [-1, 2, -1],
#     [0, -1, 2]
# ])
# print(repr(A))

# A = A.extend(IDENTITY_MATRIX(3))
# print(A)
# A = A.multiply_row(1, -1).switch_rows(0, 1).add_row(1, 0, -2)
# print(A)
# A = A.multiply_row(2, -1).switch_rows(1, 2).add_row(2, 1, -3)
# print(A)
# A = A.multiply_row(2, 1/4)
# print(A)
# A = A.add_row(1, 2, 2).add_row(0, 1, 2).add_row(0, 2, -1)
# print(A)
# A = A.sub_matrix(0, 2, 3, 5)
# print(A)

# B = Matrix(3, 3, [
#     [2, -1, 0],
#     [-1, 2, -1],
#     [0, -1, 2]
# ])
# print(B.inverse())

A = CONSTANT_MATRIX(5, 5, 2).project(float)
print(repr(A))