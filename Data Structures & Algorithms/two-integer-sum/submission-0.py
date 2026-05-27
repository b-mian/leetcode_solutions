class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapping = {}

        for i, v in enumerate(nums):
            diff = target - v
            if diff in mapping.keys():
                return [mapping[diff], i]
            mapping[v] = i
        
