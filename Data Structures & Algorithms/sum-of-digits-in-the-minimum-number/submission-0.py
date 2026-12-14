class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        nums.sort()
        val = str(nums[0])
        res = 0
        for c in val:
            res += int(c)
        return 1 if res % 2 == 0 else 0