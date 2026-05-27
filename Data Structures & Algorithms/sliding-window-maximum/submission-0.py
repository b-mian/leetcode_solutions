class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        L, R = 0, k - 1
        res, curr_max = [], nums[L]
        while R < len(nums):
            window = nums[L:L+k]
            curr_max = max(window)
            res.append(curr_max)
            L += 1
            R += 1
        print(res)
        return res