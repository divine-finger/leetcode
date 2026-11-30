class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n <= 0:
            return False
        if n in [1,3,9,27,81,243,729,2187,6561]:
            return True
        while n % 3 == 0:
            n //= 3
        return n == 1