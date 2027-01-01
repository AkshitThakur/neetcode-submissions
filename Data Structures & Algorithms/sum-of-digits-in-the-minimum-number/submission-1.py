class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        mn = min(nums)
        total = 0
        while mn>0:
            total += mn%10
            mn //= 10
        return 1 if total%2==0 else 0
