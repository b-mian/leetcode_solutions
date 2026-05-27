class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res, curr_subset = [], []
        i = 0
        # Time: O(nlogn) to sort the array
        candidates.sort()
        # Time: O(nlogn+n) because all n elements in subarray (worst case)
        # Space: O(n)??
        def generate_combinations(nums, result, subset, i):
            # two base cases: equals target and out of bounds (array or target)
            if sum(subset) == target:
                result.append(subset.copy())
                return
            if i >= len(nums) or sum(subset) > target:
                return
            subset.append(nums[i])
            generate_combinations(nums, result, subset, i+1)
            # backtrack
            subset.pop()
            # do not include the same subset twice
            while i+1 < len(nums) and nums[i+1] == nums[i]:
                i += 1
            generate_combinations(nums, result, subset, i+1)

            return result
        return generate_combinations(candidates, res, curr_subset, 0)