class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        

        dp = []

        for i in range(m+1):
            row = []


            for j in range((n)+1):
                row.append(0)


            dp.append(row)


        dp[m-1][n-1] = 1

        for i in range((m)-1,-1,-1):
            for j in range((n)-1,-1,-1):
                dp[i][j] += dp[i+1][j] + dp[i][j+1] 


        print(dp)

        return dp[0][0]