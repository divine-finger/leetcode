class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        return sorted(nums,key=nums.count)[:2]