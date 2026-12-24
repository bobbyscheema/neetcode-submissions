class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        res = []
        for i in range(len(arr) - 1):
            high = 0
            for j in range(i + 1, len(arr)):
                if arr[j] > high:
                    high = arr[j]
            res.append(high)
        res.append(-1)
        return res
        