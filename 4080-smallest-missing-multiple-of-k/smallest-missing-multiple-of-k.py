class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        m=[x for x in nums if x%k==0]
        if m==[]:
            return k
        ma=max(m)
        re=[x*k for x in range(1,(ma//k)+1)]
        if set(re)-set(nums)==set():
            return ma+k
        return min(set(re)-set(nums))