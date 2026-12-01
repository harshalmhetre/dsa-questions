class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        
        m = len(matrix)
        n = len(matrix[0])

        l = 0 
        r  = (m * n) -1  # last index as complete linear array 
        # Implementing binary search on whole matrix 
        while l <= r :

            mid = (r + l ) // 2  # get the middle of the whole matrix indices 

            i , j  = (mid // n)  , mid % n # get i and j from mid as dividing by row will give the row no. and modulo row will give the column no. 
            
            if matrix[i][j] == target :
                return True 
            elif matrix[i][j] <  target :
                l = mid + 1
            else :
                r = mid - 1
        
        return False 

        
