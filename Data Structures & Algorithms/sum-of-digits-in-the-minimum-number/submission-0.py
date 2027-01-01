class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        mn = min(nums)
        total = 0
        for n in str(mn):
            total += int(n)
        return 1 if total%2==0 else 0
