class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, curr_subset = [], []
        i = 0
        # O(nlogn) to sort the array
        candidates.sort()

        def generate_combinations(nums, result, subset, i):
            if sum(subset) == target:
                result.append(subset.copy())
                return
            if i >= len(nums) or sum(subset) > target:
                return
            subset.append(nums[i])
            generate_combinations(nums, result, subset, i+1)
            subset.pop()
            while i+1 < len(nums) and nums[i+1] == nums[i]:
                i += 1
            generate_combinations(nums, result, subset, i+1)

            return result
        print(candidates)
        return generate_combinations(candidates, res, curr_subset, 0)