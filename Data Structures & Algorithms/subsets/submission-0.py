class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        def subsetsResult(numbers):
            res, currSet = [], []
            generator(numbers, currSet, res, 0)
            return res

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