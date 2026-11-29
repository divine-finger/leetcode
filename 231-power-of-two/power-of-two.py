class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if 0<n<2147483647:
            from math import log
            c=float(format(math.log(n,2),".9f"))
            return c%1==0.0
        return False