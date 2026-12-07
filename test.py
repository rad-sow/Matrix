from matrix import *

A = Matrix(2, 2, matrix=[
    [1, 2],
    [3, 4]
])
B = Matrix(2, 2, matrix=[
    [4, 3],
    [2, 1]
])
print("A")
print(repr(A))
print("B")
print(repr(B))

print("A+B")
print(A+B)

print("A*B")
print(A*B)
print("B*A")
print(B*A)

print("A transposed")
print(A.transpose())

print("\n\nIdentity matrix")
print(IDENTITY_MATRIX(5))

print("\n\nExtended matrix")
C = Matrix(5, 3, [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [0, 1, 2],
    [3, 4, 5]
]).extend(IDENTITY_MATRIX(5))
print(C)
print("r2 <-> r3")
print(C.switch_rows(2, 3))


print("\n\nConstant matrix with values 8 and size 10x4")
D = CONSTANT_MATRIX(10, 4, 8)
print(D)