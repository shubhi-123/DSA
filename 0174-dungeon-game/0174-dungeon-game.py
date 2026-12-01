class Solution:
    def calculateMinimumHP(self,dungeon:List[List[int]])->int:
        rows=len(dungeon)
        cols=len(dungeon[0])
        dp=[[-1]*cols for _ in range(rows)]

        def f(i,j):
            if i>=rows or j>=cols:
                return float('inf')
            if i==rows-1 and j==cols-1:
                return max(1,1-dungeon[i][j])
            if dp[i][j]!=-1:
                return dp[i][j]
            right=f(i,j+1)
            down=f(i+1,j)
            need=min(right,down)
            dp[i][j]=max(1,need-dungeon[i][j])
            return dp[i][j]
            
        return f(0,0)