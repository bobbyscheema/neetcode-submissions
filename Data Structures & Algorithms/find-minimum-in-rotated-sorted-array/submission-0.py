class Solution:
    def findMin(self, nums: List[int]) -> int:
        curr_min = nums[0]

        for n in nums:
            if n < curr_min:
                curr_min = n
        return curr_min
