class Solution:
    
    def spiralOrder(self, matrix):
        res = []
        return self.priv(matrix, len(matrix), len(matrix[0]), res, 0 , 0)


    def priv(self, matrix, rows, cols, res, start_row, start_col):
        ##print(rows, cols, start_row, start_col)

        if rows <= 0 or cols <= 0: 
            print(res)
            return res
        

        for i in range(start_col, start_col + cols):
            #print(matrix[start_row][i])
            res.append(matrix[start_row][i])

        for j in range(start_row+1, start_row + rows):
            #print(matrix[j][start_col+cols-1])
            res.append(matrix[j][start_col+cols-1])
        
        if rows != 1:
            for i in range(start_col+cols-2, start_col-1, -1):
                #print(matrix[start_row+rows-1][i])
                res.append(matrix[start_row+rows-1][i])
        
        if cols != 1:
            for j in range(start_row+rows-2, start_row, -1):
                #print(matrix[j][start_col])
                res.append(matrix[j][start_col])

        new_start_row = start_row + 1
        new_start_col = start_col + 1

        new_rows = rows - 2
        new_cols = cols - 2

        return self.priv(matrix, new_rows, new_cols, res, new_start_row, new_start_col)






    



