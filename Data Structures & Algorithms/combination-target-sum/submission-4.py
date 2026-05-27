class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        def backtracker(index, combinations, currCombinations, total):
            # base cases
            if sum(currCombinations) == target:
                combinations.append(currCombinations.copy())
                return
            if index >= len(nums) or sum(currCombinations) > target:
                return
            # backtrack (include same number)
            currCombinations.append(nums[index])
            backtracker(index, combinations, currCombinations, total+nums[index])
            currCombinations.pop()
            # backtrack (do not include same number)
            backtracker(index+1, combinations, currCombinations, total)
            
        
        combs, currCombs = [], []
        backtracker(0, combs, currCombs, 0)
        return combs

                