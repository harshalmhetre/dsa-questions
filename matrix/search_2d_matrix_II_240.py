class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        r = len(matrix[0]) - 1 # right 
        t = 0 # top 
        # start from top right corner to prun the result 

        while  r >= 0 and t < len(matrix)  :

            if matrix[t][r] == target : # if we get the outcome return True 
                return True 
            elif matrix[t][r] > target : # to prun the right column if top of the column is greater than target 
                r -= 1
            else :# matrix[t][r] < target : Prun top row if the last top right element is smaller than the target 
                t += 1
            
            
            
        return  False

            
            
