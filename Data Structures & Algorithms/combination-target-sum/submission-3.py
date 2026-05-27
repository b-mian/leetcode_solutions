class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        def combinations(n, t):
            res, curr_combs = [], []
            i = 0
            generateCombinations(n, res, curr_combs, t, i)
            return res

        def generateCombinations(numbers, result, curr_subset, target_num, i):
            # two base cases: sum is equal to target and sum greater or at end of numbers list
            if sum(curr_subset) == target_num:
                result.append(curr_subset.copy())
                return
            if sum(curr_subset) > target_num or i >= len(nums):
                return
            # append the same number numbers[i]
            curr_subset.append(numbers[i])
            generateCombinations(numbers, result, curr_subset, target_num, i)
            # backtrack when sum of combination is greater than target by recursively popping values up the 'tree'
            curr_subset.pop()
            # after backtracking, we increment i (do not include i-1)
            generateCombinations(numbers, result, curr_subset, target_num, i+1)

        return combinations(nums, target)
        




