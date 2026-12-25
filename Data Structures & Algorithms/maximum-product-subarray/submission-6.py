class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxP, minP = 1, 1
        res = max(nums)

        for n in nums:
            tmp = maxP * n
            maxP = max(n * maxP, n * minP, n)
            minP = min(tmp, n * minP, n)
            res = max(res, maxP, minP)
            
        return res
        