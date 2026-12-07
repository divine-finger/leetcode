class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if 0<n<2147483647:
            from math import log
            c=float(format(math.log(n,4),".9f"))
            return c%1==0.0
        return False