class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)
        mn = min(nums)
        seen = [False] * n
        for num in nums:
            index = num - mn
            if index>=n or seen[index]:
                return False
            seen[index] = True
        return True