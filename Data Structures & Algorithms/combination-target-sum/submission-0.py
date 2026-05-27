class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        def combinations(n, t):
            res, curr_combs = [], []
            i, s = 0, 0
            generateCombinations(n, res, curr_combs, t, i, s)
            return res

        def generateCombinations(numbers, result, curr_subset, target_num, i, summation):
            if sum(curr_subset) == target_num:
                result.append(curr_subset.copy())
                return
            elif sum(curr_subset) > target_num:
                return
            if i >= len(nums):
                return
            curr_subset.append(numbers[i])
            generateCombinations(numbers, result, curr_subset, target_num, i, summation)
            curr_subset.pop()
            print(curr_subset)
            i += 1
            generateCombinations(numbers, result, curr_subset, target_num, i, summation)
        return combinations(nums, target)
        




