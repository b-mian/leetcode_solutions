from collections import defaultdict

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # initialize all values to 1 (since smallest possible subseq is len 1)
        LIS = [1] * len(nums)
        # loop from back of list to front
        for i in range(len(nums)-1, -1, -1):
            for j in range(i+1, len(nums)):
                # condition is met
                if nums[i] < nums[j]:
                    # update length at index i 
                    LIS[i] = max(LIS[i], 1 + LIS[j])
        return max(LIS)

