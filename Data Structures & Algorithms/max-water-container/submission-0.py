class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        maximum = 0
        curr_height = 0
        while r != l:
            if heights[r] >= heights[l]:
                curr_height = heights[l]*(r-l)
                l += 1
            else:
                curr_height = heights[r]*(r-l)
                r -= 1
            maximum = max(curr_height, maximum)
        return maximum