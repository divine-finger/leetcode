class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        re=[x for x in range(min(nums),max(nums)+1)]
        d= list(set(re)-set(nums))
        d.sort()
        return d