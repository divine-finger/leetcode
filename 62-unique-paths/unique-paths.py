class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        def fact(x):
            res = 1
            for i in range(2, x + 1):
                res *= i
            return res

        return fact(m + n - 2) // (fact(m - 1) * fact(n - 1))