# Matrix

A lightweight, dependency-free Python implementation of a `Matrix` class supporting basic arithmetic, elementary row/column operations, determinants, and matrix inversion.

Built with only Python standard library (`math`)

## Features

- **Matrix initialization and indexing**: Create matricies of any size with automatic zero-padding for missing values, and `m[row][column]` data access.
- **Arithmetic and comparison operators**: `+`, `-`, `*` (scalar and matrix multiplication), `=`, `!=` (floating-point tolerant with `math.isclose`).
- **Elementary operators**: Switch, scale, add rows and columns while leaving the original matrix unchanged.
- **Utilities**: Transpose, extend (concatenate horizontally), extract sub-matricies, fill in-place, and type projection (`project`).
- **Factory helpers**: `IDENTITY_MATRIX(size)` and `CONSTANT_MATRIX(rows, columns, value)`.

## Requirements
- Python 3.10+ (uses structural pattern mathing `match`/`case` and modern type hints).
- No external dependencies.

## Usage

### Creating matricies

```python
from matrix import *

# 2x2 matrix with initial values
A = Matrix(2, 2, [
    [1, 2],
    [3, 4]
])

# 3x3 zero matrix (missing values default to 0)
Z = Matrix(3, 3)

# Helper constructors
I = IDENTITY_MATRIX(3)
C = CONSTANT_MATRIX(2, 3, 5)
```

### Arithmetic and comparisons

```python
B = Matrix(2, 2, [
    [5, 6],
    [7, 8]
])

print(A + B)                            # addition
print(A - B)                            # substraction
print(A * 2)                            # scalar multiplication
print(A * B)                            # matrix multiplication
print(A == B)                           # comparison
```

### Determinant, inverse, transpose

```python
det = A.determinant()                   # -2
inv = A.inverse()                       # inverse via Gauss-Jordan elimination
T = A.transpose()                       # transposed copy

print(repr(A))                          # prints dimensions, determinant, and inverse
```

### Row, column and structural operations

```python
A.switch_rows(0, 1)
A.switch_columns(0, 1)
A.multiply_row(0, 3)
A.multiply_column(1, 2)
A.add_row(0, 1, multiplier=2)           # r0 = r0 + 2 * r1
A.add_column(0, 1, multiplier=-1)       # c0 = c0 - c1

extended = A.extend(I)                  # Horizontal concatenation (must share row count)
sub = extended.sub_matrix(0, 1, 0, 1)
ints = A.project(int)                   # Cast all elements to a target type

A.fill(0)                               # Mutates A in-place
```

## API Reference

| Method / Function | Parameters | Returns | Description |
| :--- | :--- | :--- | :--- |
| `Matrix(rows, columns, matrix=[[]])` | `rows: int`, `columns: int`, `matrix: list[list[float]]` | `Matrix` | Creates a `rows x columns` matrix, zero-padding any missing entries. |
| `__getitem__(key)` | `key: int` | `list[float]` | Accesses a row via `m[row]`. |
| `__setitem__(key, value)` | `key: int`, `value: float` | `None` | Replaces a row via `m[row] = value`. |
| `__str__()` | — | `str` | Formats matrix rows with values rounded to 10 decimal places. |
| `__repr__()` | — | `str` | Returns dimensions, contents, determinant, and inverse (or error messages if undefined). |
| `__eq__(otherMatrix)` | `otherMatrix: Matrix` | `bool` | Checks element-wise equality using `math.isclose` (`rel_tol=1e-9`, `abs_tol=1e-12`). |
| `__ne__(otherMatrix)` | `otherMatrix: Matrix` | `bool` | Returns the negation of `__eq__`. |
| `__add__(otherMatrix)` | `otherMatrix: Matrix` | `Matrix` | Adds two matrices of identical dimensions. |
| `__sub__(otherMatrix)` | `otherMatrix: Matrix` | `Matrix` | Subtracts two matrices of identical dimensions. |
| `__mul__(other)` | `other: int \| float \| Matrix` | `Matrix` | Performs scalar or matrix multiplication. |
| `isSquare()` | — | `bool` | Returns `True` if `rows == columns`. |
| `transpose()` | — | `Matrix` | Returns a transposed copy without mutating the original. |
| `fill(value)` | `value: float` | `None` | Replaces every element with `value` in-place. |
| `extend(M)` | `M: Matrix` | `Matrix` | Concatenates `M` to the right (requires matching row counts). |
| `switch_rows(r1, r2)` | `r1: int`, `r2: int` | `Matrix` | Returns a copy with rows `r1` and `r2` swapped. |
| `switch_columns(c1, c2)` | `c1: int`, `c2: int` | `Matrix` | Returns a copy with columns `c1` and `c2` swapped. |
| `multiply_row(row, value)` | `row: int`, `value: float` | `Matrix` | Returns a copy with `row` multiplied by `value`. |
| `multiply_column(column, value)` | `column: int`, `value: float` | `Matrix` | Returns a copy with `column` multiplied by `value`. |
| `add_row(r1, r2, multiplier=1)` | `r1: int`, `r2: int`, `multiplier: float` | `Matrix` | Returns a copy where `r1 = r1 + multiplier * r2`. |
| `add_column(c1, c2, multiplier=1)` | `c1: int`, `c2: int`, `multiplier: float` | `Matrix` | Returns a copy where `c1 = c1 + multiplier * c2`. |
| `sub_matrix(r_start, r_end, c_start, c_end)` | `r_start, r_end, c_start, c_end: int` | `Matrix` | Returns an inclusive sub-matrix slice. |
| `determinant()` | — | `float` | Computes the determinant of a square matrix. |
| `inverse()` | — | `Matrix` | Computes the inverse of an invertible square matrix. |
| `project(target_type)` | `target_type: type` | `Matrix` | Casts all elements to `target_type` (e.g., `int`, `float`). |
| `IDENTITY_MATRIX(size)` | `size: int` | `Matrix` | Generates a `size x size` identity matrix. |
| `CONSTANT_MATRIX(rows, columns, value)` | `rows: int`, `columns: int`, `value: float` | `Matrix` | Generates a `rows x columns` matrix filled with `value`. |