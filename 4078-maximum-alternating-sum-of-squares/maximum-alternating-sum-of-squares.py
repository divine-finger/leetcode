class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        squares = sorted(x * x for x in nums)
        cut = len(nums) // 2
        return sum(squares[cut:]) - sum(squares[:cut])