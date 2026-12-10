
class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        avg=sum(nums)//len(nums)
        if avg<0:
            avg=0
        if max(nums)<0:
            return 1
        r=[x for x in range(avg+1,max(nums)+1)]
        if set(r)-set(nums)==set():
            return max(nums)+1
        return min(set(r)-set(nums))