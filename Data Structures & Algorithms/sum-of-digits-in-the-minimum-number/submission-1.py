class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        min_elem = nums[0]
        for n in nums:
            if n < min_elem:
                min_elem = n
        val = str(min_elem)
        res = 0
        for c in val:
            res += int(c)
        return 1 if res % 2 == 0 else 0
