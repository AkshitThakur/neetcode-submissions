class TwoSum:
    def __init__(self):
        self.counts = {}

    def add(self, number: int) -> None:
        self.counts[number] = self.counts.get(number, 0) + 1
        
    def find(self, value: int) -> bool:
        for num, count in self.counts.items():
            complement = value - num
            if complement != num:
                if complement in self.counts.keys():
                    return True
            elif count>1:
                return True
        return False
