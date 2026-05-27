class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, 1
        while r != l and r < len(numbers):
            curr_sum = numbers[l] + numbers[r]
            if curr_sum == target:
                return [l+1, r+1]
            # at end of list
            if r == len(numbers)-1:
                l += 1
                r = l + 1
            else:
                r += 1
