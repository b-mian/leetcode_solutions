class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # O(n * 2^k) -> n numbers in biggest subarray, and 2^k subarrays (each input n in nums doubles the size of result)
        def subsetsResult(numbers):
            res, currSet = [], []
            generator(numbers, currSet, res, 0)
            return res

        # idea: for each num in numbers, we can include it or disclude it in the subarray, forming a decision tree
        def generator(numbers, currSet, result, i):
            if i >= len(numbers):
                result.append(currSet.copy())
                return
            # include the current number
            currSet.append(numbers[i])
            generator(numbers, currSet, result, i+1)
            currSet.pop()
            # do not include the current number
            generator(numbers, currSet, result, i+1)
        return subsetsResult(nums)