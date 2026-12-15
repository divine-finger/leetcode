class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        temp = []
        for key, val in Counter(nums).items():
            if val==1:
                temp.append(key)
        return temp