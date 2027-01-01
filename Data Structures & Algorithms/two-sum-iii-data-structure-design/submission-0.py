class TwoSum:
    def __init__(self):
        self.nums = []

    def add(self, number: int) -> None:
        l, r = 0, len(self.nums)
        while l<r:
            mid = (l+r)//2
            if self.nums[mid] < number:
                l = mid+1
            else:
                r = mid
        self.nums.insert(l, number)

    def find(self, value: int) -> bool:
        l, r = 0, len(self.nums)-1
        while l<r:
            currentSum = self.nums[l] + self.nums[r]
            if currentSum == value:
                return True
            elif currentSum < value:
                l += 1
            else:
                r -= 1
        return False
