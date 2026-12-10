class Solution:
    def maxProduct(self, n: int) -> int:
        r=list(str(n))
        max1=int(max(r))
        r.remove(str(max1))
        return max1 *int(max(r))