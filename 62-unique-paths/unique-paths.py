class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = []

        for i in range(m):
            row = []
            for j in range(n):
                row.append(-1)
            dp.append(row)

        def solve(i, j):
            if i == m - 1 and j == n - 1:
                return 1

            if i >= m or j >= n:
                return 0

            if dp[i][j] != -1:
                return dp[i][j]

            right = solve(i, j + 1)
            down = solve(i + 1, j)

            dp[i][j] = right + down
            return dp[i][j]

        return solve(0, 0)