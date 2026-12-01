class Solution:
    def dfs(self , grid , i , j ): # Traversal Algorithm to traverse the graph for the island 
      # Ensure that the values of i and j are in the grid only .
        if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] == 1:
            return 
        grid[i][j] = 1
        for x , y in ([0 , 1 ] , [1 , 0 ] , [-1 , 0] , [0 , -1 ]): # To trverse the all four sides from one node 
            ix , jy = i + x , j+ y
            
            self.dfs(grid , ix , jy )
        

    def closedIsland(self, grid: list[list[int]]) -> int:

        r = len(grid)
        c = len(grid[0])
        # To mark the border area island that they are visited 
        for i in range(r):
            if grid[i][0] == 0  :
                self.dfs(grid , i , 0 )
                self.dfs(grid , i , c-1  )
        # To mark the column wise first column and last column at border 
        for i in range(c):
            if grid[0][i] == 0  :
                self.dfs(grid , 0 , i) 
                self.dfs(grid , r-1 , i)

        res = 0 # To maintain the counter of the islands 
        #print(grid)
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 0:
                    self.dfs(grid , i , j )
                    res += 1
            
        return res 
