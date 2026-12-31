class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)
        return len(set(nums))==n and max(nums)-min(nums)==n-1