class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)
        mn = min(nums)
        for i in range(mn, mn+n):
            found = False
            for num in nums:
                if num==i:
                    found =True
                    break
            if not found:
                return False
        return True