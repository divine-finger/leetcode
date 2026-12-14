class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        c=0
        for x in nums:
            c+=str(x).count(str(digit))
        return c