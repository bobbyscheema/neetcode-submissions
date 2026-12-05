class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        m = {}

        for i in range(1, len(numbers) - 1):
            for j in range(i, len(numbers) - 1):
                if i < j and numbers[i] + numbers[j] == target:
                    return [i, j]
        return -1

