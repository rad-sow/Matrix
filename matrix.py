class Matrix:
    def __init__(self, rows : int, columns : int, matrix : list[list[float]] = [[]]):
        """Matrix constructor\n
        rows, columns (int)         - matrix size\n
        matrix (list[list[float]])  - values to insert at the beginning of the matrix"""
        self.rows = rows
        self.columns = columns
        self.matrix = []
        for r in range(self.rows):
            self.matrix.append([])
            for c in range(self.columns):
                if r < len(matrix) and c < len(matrix[r]):
                    self.matrix[r].append(matrix[r][c])
                else:
                    self.matrix[r].append(0)

    def __getitem__(self, key):
        return self.matrix[key]

    def __setitem__(self, key, value : float):
        self.matrix[key] = value

    def __str__(self):
        """Print out the matrix contents"""
        res = ""
        for r in self.matrix:
            res += str(r)
            res += "\n"
        return res

    def __repr__(self):
        """Matrix contents and parameters"""
        res = f"RxC: {self.rows}x{self.columns}\n"
        for r in self.matrix:
            res += str(r)
            res += "\n"
        return res

    def __eq__(self, otherMatrix : Matrix):
        if otherMatrix.rows != self.rows or otherMatrix.columns != self.columns: return False
        for r in range(self.rows):
            for c in range(self.columns):
                if self[r][c] != otherMatrix[r][c]:
                    return False
        return True

    def __ne__(self, otherMatrix : Matrix):
        return not self.__eq__(otherMatrix)

    def __add__(self, otherMatrix : Matrix):
        if self.rows != otherMatrix.rows or self.columns != otherMatrix.columns:
            raise TypeError(f"You can't add together two matrices of different sizes - ({self.rows}x{self.columns}), ({otherMatrix.rows}x{otherMatrix.columns})")
        tempMatrix = Matrix(self.rows, self.columns)
        for r in range(tempMatrix.rows):
            for c in range(tempMatrix.columns):
                tempMatrix[r][c] = self[r][c] + otherMatrix[r][c]
        return tempMatrix

    def __sub__(self, otherMatrix : Matrix):
        if self.rows != otherMatrix.rows or self.columns != otherMatrix.columns:
            raise TypeError(f"You can't substract two matrices of different sizes - ({self.rows}x{self.columns}), ({otherMatrix.rows}x{otherMatrix.columns})")
        tempMatrix = Matrix(self.rows, self.columns)
        for r in range(tempMatrix.rows):
            for c in range(tempMatrix.columns):
                tempMatrix[r][c] = self[r][c] - otherMatrix[r][c]
        return tempMatrix

    def __mul__(self, other):
        match other:
            case int() | float():
                tempMatrix = Matrix(self.rows, self.columns)
                for r in range(self.rows):
                    for c in range(self.columns):
                        tempMatrix[r][c] = self[r][c] * other
                return tempMatrix
            case Matrix():
                if self.columns != other.rows:
                    raise ValueError(f"Can't multiply matricies of provided sizes - ({self.rows}x{self.columns}), ({other.rows}x{other.columns})")
                tempMatrix = Matrix(self.rows, other.columns)
                for r in range(tempMatrix.rows):
                    for c in range(tempMatrix.columns):
                        for x in range(self.columns):
                            tempMatrix[r][c] += self[r][x] * other[x][c]
                return tempMatrix
            case _:
                return NotImplemented

    def isSquare(self) -> bool:
        """Returns True if the matrix is square"""
        return self.rows == self.columns
    
    def transpose(self) -> Matrix:
        """Returns a transposed matrix without changing the original"""
        tempMatrix = Matrix(self.columns, self.rows)
        for r in range(self.rows):
            for c in range(self.columns):
                tempMatrix[r][c] = self[c][r]
        return tempMatrix

    def fill(self, value : float) -> None:
        self.matrix = [[value for _ in range(self.columns)] for _ in range(self.rows)]
        return

    def extend(self, M : Matrix) -> Matrix:
        """Returns current matrix extended by provided matrix M, without changing the original"""
        if M.rows != self.rows: raise ValueError(f"Both matricies need to have the same amount of rows - ({self.rows}x{self.columns}), ({M.rows}x{M.columns})")
        tempMatrix = Matrix(self.rows, self.columns + M.columns, self.matrix)
        for r in range(M.rows):
            for c in range(M.columns):
                tempMatrix[r][self.columns+c] = M[r][c]
        return tempMatrix

    def switch_rows(self, r1 : int, r2 : int) -> Matrix:
        """Return matrix with r1 and r2 switched without changing the original"""
        if r1 < 0 or r1 >= self.rows or r2 < 0 or r2 >= self.rows: raise ValueError(f"This matrix has {self.rows} rows")
        return Matrix(self.rows, self.columns, [[self[r2 if r == r1 else r1 if r == r2 else r][c] for c in range(self.columns)] for r in range(self.rows)])

    def switch_columns(self, c1 : int, c2 : int) -> Matrix:
        """Return matrix with c1 and c2 switched without changing the original"""
        if c1 < 0 or c1 >= self.columns or c2 < 0 or c2 >= self.columns: raise ValueError(f"This matrix has {self.columns} columns")
        return Matrix(self.rows, self.columns, [[self[r][c1 if c == c2 else c2 if c == c1 else c] for c in range(self.columns)] for r in range(self.rows)])

    def multiply_row(self, row : int, value : float) -> Matrix:
        """Return matrix with selected row multiplied by value"""
        if row < 0 or row >= self.rows: raise ValueError(f"This matrix has {self.rows} rows")
        return Matrix(self.rows, self.columns, [[self[r][c] * (value if r == row else 1) for c in range(self.columns)] for r in range(self.rows)])

    def multiply_column(self, column : int, value : float) -> Matrix:
        """Return matrix with selected column multiplied by value"""
        if column < 0 or column >= self.rows: raise ValueError(f"This matrix has {self.column} columns")
        return Matrix(self.rows, self.columns, [[self[r][c] * (value if c == column else 1) for c in range(self.columns)] for r in range(self.rows)])

    def add_row(self, r1 : int, r2 : int, multiplier : float = 1):
        """Return matrix where r1 = r1 + multiplier * r2"""
        if r1 < 0 or r1 >= self.rows or r2 < 0 or r2 >= self.rows: raise ValueError(f"This matrix has {self.rows} rows")
        return Matrix(self.rows, self.columns, [[self[r][c] + (self[r2][c] * multiplier if r == r1 else 0) for c in range(self.columns)] for r in range(self.rows)])

    def add_column(self, c1 : int, c2 : int, multiplier : float = 1):
        """Return matrix where c1 = c1 + multiplier * c2"""
        if c1 < 0 or c1 >= self.rows or c2 < 0 or c2 >= self.rows: raise ValueError(f"This matrix has {self.columns} columns")
        return Matrix(self.rows, self.columns, [[self[r][c] + (self[r][c2] * multiplier if c == c1 else 0) for c in range(self.columns)] for r in range(self.rows)])

    def determinant(self) -> float:
        """Returns the determinant of a square matrix"""
        if not self.isSquare(): raise ValueError(f"Can't count the determinant of a non-square matrix")
        if self.rows == 1:
            return self[0][0]

        if self.rows == 2:
            return self[0][0] * self[1][1] - self[0][1] * self[1][0]

        res = 0

        for col in range(self.rows):
            sub = [[0 for _ in range(self.rows - 1)] for _ in range(self.rows - 1)]

            for i in range(1, self.rows):
                subcol = 0

                for j in range(self.rows):
                    if j == col:
                        continue

                    sub[i - 1][subcol] = self[i][j]
                    subcol += 1
            sign = 1 if col % 2 == 0 else -1

            res += sign * self[0][col] * self.determinant(sub)

        return res

    def project(self, target_type : type) -> Matrix:
        """Tries to project all values in a matrix to provided type if possible"""
        try:
            return Matrix(self.rows, self.columns, [[target_type(self[r][c]) for c in range(self.columns)] for r in range(self.rows)])
        except:
            raise ValueError(f"Can't project this matrix to a ({target_type.__name__}) type")


def IDENTITY_MATRIX(size : int) -> Matrix:
    """Generate an identity matrix of size \"size\"\n\n
    1 0 0 0 0 ...\n
    0 1 0 0 0 ...\n
    0 0 1 0 0 ... \n
    ...
    -"""
    return Matrix(size, size, [[1 if r == c else 0 for c in range(size)] for r in range(size)])

def CONSTANT_MATRIX(rows : int, columns : int, value : float) -> Matrix:
    """Generate a constant matrix of given size and value"""
    return Matrix(rows, columns, [[value for _ in range(columns)] for _ in range(rows)])