class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        memo = {}
        def paths(i, j):
            if i == m - 1 and j == n - 1:
                return 1
            
            if i >= m or j >= n:
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]

            memo[(i, j)] = paths(i + 1, j) + paths(i, j + 1)
            return memo[(i, j)]
        
        return paths(0, 0)