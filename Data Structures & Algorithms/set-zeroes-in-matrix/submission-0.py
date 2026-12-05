class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        col_hash = set()
        row_hash = set()

        
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    col_hash.add(j)
                    row_hash.add(i)  
                
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if i in row_hash or j in col_hash:
                    matrix[i][j] = 0
        