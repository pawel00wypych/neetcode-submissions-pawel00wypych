class TwoSum:
    def __init__(self):
        self.count = {}

    def add(self, number: int) -> None:
        self.count[number] = self.count.get(number, 0) + 1
        
    def find(self, value: int) -> bool:
        for num, cnt in self.count.items():
            diff = value - num
            if diff != num:
                if diff in self.count:
                    return True
            elif cnt > 1:
                return True
        return False
