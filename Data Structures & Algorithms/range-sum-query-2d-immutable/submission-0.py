class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        self.rows = len(matrix)
        self.cols = len(matrix[0])
        
        self.sum_matrix = [[0] * (self.cols+1) for i in range(self.rows+1)]
        prefix = 0
        for i in range(self.rows):
            for j in range(self.cols):
                prefix += self.matrix[i][j]
                self.sum_matrix[i+1][j+1] = self.sum_matrix[i][j+1] + prefix
            prefix = 0
        





    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1 += 1
        row2 += 1
        col1 += 1
        col2 += 1

        bottom_right = self.sum_matrix[row2][col2]
        bottom_left = self.sum_matrix[row2][col1-1]
        top_right = self.sum_matrix[row1 - 1][col2]
        top_left =  self.sum_matrix[row1 - 1][col1 - 1]


        result = bottom_right - bottom_left - top_right + top_left
        return result   


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)