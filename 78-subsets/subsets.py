from itertools import chain, combinations
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        s = list(nums)
        return list(chain.from_iterable(combinations(s, r) for r in range(len(s) + 1)))