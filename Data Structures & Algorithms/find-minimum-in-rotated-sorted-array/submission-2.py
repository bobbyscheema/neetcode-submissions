class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        res = nums[0]

        while l <= r:
            middle = int((l + r) / 2)
            if nums[middle] >= nums[r]:
                l = middle + 1
            else:
                r = middle
            res = min(res, nums[middle])
        return res
                

                



        