class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        if len(nums)-1==max(nums):
            return max(nums)+1
        for x,y in enumerate(sorted(nums)):
            if x!=y:
                return y-1
