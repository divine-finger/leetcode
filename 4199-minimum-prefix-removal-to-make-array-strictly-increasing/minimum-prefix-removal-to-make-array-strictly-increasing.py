class Solution:
    def minimumPrefixLength(self, nums: list[int]) -> int:
        n = len(nums)
        idx = n - 1
        while idx > 0 and nums[idx] > nums[idx - 1]:
            idx -= 1
        return idx