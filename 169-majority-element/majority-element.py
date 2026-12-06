class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        for x in set(nums):
            if nums.count(x)>=len(nums)/2:
                return x