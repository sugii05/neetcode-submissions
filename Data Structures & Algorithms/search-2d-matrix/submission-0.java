class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        
       int rows = matrix.length;
       int cols = matrix[0].length;

       if (matrix == null || matrix[0] == null) {
        return false;
       }

       int left = 0;
       int right = cols*rows - 1;

       while (left <= right) {
            int m = left + (right-left)/2;
            int m_row = m / cols;
            int m_col = m % cols; 
            System.out.println(left);
            System.out.println(right);
            System.out.println(m);

            if (matrix[m_row][m_col] == target) {
                return true;

            }
            if (matrix[m_row][m_col]> target) {
                right = m - 1;

            } else {
                left = m + 1;
            }
            
       }

        return false;
       
    }
}
