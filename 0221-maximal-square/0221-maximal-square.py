class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        rows=len(matrix)
        cols=len(matrix[0])
        dp=[[0]*cols for i in range(rows)]
        maxi=0

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j]=="1":
                    dp[i][j]=1
                    if i>0 and j>0:
                        dp[i][j]=dp[i][j]+ min(dp[i-1][j],dp[i-1][j-1],dp[i][j-1])
                    maxi=max(maxi,dp[i][j])

        return maxi**2