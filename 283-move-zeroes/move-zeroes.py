class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        p=0
        for x in nums:
            if x!=0:
                nums[p]=x
                p+=1
        for x in range(p,len(nums)):
            nums[x]=0

        """
        Do not return anything, modify nums in-place instead.
        """
        