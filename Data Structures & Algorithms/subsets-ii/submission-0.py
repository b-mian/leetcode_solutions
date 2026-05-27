class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        # sorting in O(nlog(n))
        sorted_nums = nums.sort()

        # O(nlog(n)+n)
        def generate_subsets(numbers, result, curr_subset, i):
            if i >= len(numbers):
                result.append(curr_subset.copy())
                return
            # include numbers[i]
            curr_subset.append(numbers[i])
            generate_subsets(numbers, result, curr_subset, i+1)
            # backtrack
            curr_subset.pop()
            # do not add same subset twice in result
            while i + 1 < len(numbers) and numbers[i] == numbers[i+1]:
                i += 1
            # do not include numbers[i] if duplicate of previous entry in list
            generate_subsets(numbers, result, curr_subset, i+1)

            return result


        return generate_subsets(nums, res, [], 0)
