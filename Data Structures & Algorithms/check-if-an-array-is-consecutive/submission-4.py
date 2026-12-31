class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)
        mn = min(nums)
        i = 0
        while i<n:
            index = nums[i] - mn
            if index >= n:
                return False
            if index==i:
                i += 1
            elif nums[index]==nums[i]:
                return False
            else:
                nums[i], nums[index] = nums[index], nums[i]
        return True