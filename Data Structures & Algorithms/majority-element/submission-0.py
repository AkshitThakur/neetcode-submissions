class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = {}
        for n in nums:
            freq[n]= freq.get(n, 0) + 1
        max_val, max_key = 0, 0
        for k, v in freq.items():
            if v>max_val:
                max_key = k
                max_val = v
        return max_key
