class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        def combinations(n, t):
            res, curr_combs = [], []
            i = 0
            generateCombinations(n, res, curr_combs, t, i)
            return res

        def generateCombinations(numbers, result, curr_subset, target_num, i):
            if sum(curr_subset) == target_num:
                result.append(curr_subset.copy())
                return
            if sum(curr_subset) > target_num or i >= len(nums):
                return
            curr_subset.append(numbers[i])
            generateCombinations(numbers, result, curr_subset, target_num, i)
            curr_subset.pop()
            generateCombinations(numbers, result, curr_subset, target_num, i+1)
        return combinations(nums, target)
        




