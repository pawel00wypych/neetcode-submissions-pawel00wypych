class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sums = {0:1}
        res = 0
        curSum = 0

        for n in nums:
            curSum += n
            diff = curSum - k
            res += sums.get(diff, 0)
            sums[curSum] = sums.get(curSum, 0) + 1
        return res