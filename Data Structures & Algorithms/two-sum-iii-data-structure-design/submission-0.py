class TwoSum:
    def __init__(self):
        self.sum_set = set()
        self.numbers = []

    def add(self, number: int) -> None:
        if self.numbers != []:
            for n in self.numbers:
                self.sum_set.add(n+number)
        self.numbers.append(number)
        
    def find(self, value: int) -> bool:
        return value in self.sum_set
