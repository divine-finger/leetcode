class Solution:
    def sortColors(self, nums: list[int]) -> None:
        for x in range(len(nums)-1):
            for y in range(len(nums)-x-1):
                if nums[y]>nums[y+1]:
                    nums[y],nums[y+1]=nums[y+1],nums[y]
                
        """
        Do not return anything, modify nums in-place instead.
        """
        