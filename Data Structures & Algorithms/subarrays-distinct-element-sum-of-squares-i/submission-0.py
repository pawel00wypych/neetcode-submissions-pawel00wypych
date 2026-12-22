class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        total = len(nums)
        j = 2
        while j <= len(nums):
            i = 0
            for n in range(len(nums)-j+1):
                i = n
                distinct = set()
                while i < j + n:
                    distinct.add(nums[i])
                    i += 1
                total += len(distinct)**2
            j += 1
        return total