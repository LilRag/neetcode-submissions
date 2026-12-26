class NumMatrix:
# 2d matrix , handle multiple queries 
# sum of elements of matrix , inside the rectangle defined by upper left 
# so we re given the top left coordinates and bottom right coordinates , we have to find the sum of the elements in that matrix 
    def __init__(self, matrix: list[list[int]]):
        rows, cols = len(matrix), len(matrix[0])
        # (rows + 1) x (cols + 1) filled with 0s
        self.prefix = [[0] * (cols + 1) for _ in range(rows + 1)]

        for r in range(rows):
            for c in range(cols):
                self.prefix[r + 1][c + 1] = (
                    matrix[r][c]
                        + self.prefix[r][c + 1]  # sum above
                        + self.prefix[r + 1][c]  # sum to the left
                        - self.prefix[r][c]  # remove double-counted top-left overlap
                )
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return (
            self.prefix[row2 +1][col2 +1]
                - self.prefix[row1][col2+1]
                - self.prefix[row2 + 1][col1]
                + self.prefix[row1][col1] 
            )


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)