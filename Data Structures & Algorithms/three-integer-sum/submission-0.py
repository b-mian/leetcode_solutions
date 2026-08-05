class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        # can't do two-pointers without a sorted array
        nums.sort()

        for i, a in enumerate(nums):
            # if first num positive, no sum equals zero
            if a > 0:
                break
            # skip consecutive duplicate nums
            if i > 0 and a == nums[i - 1]:
                continue
            # fix the first element, use l and r as two pointers
            l, r = i + 1, len(nums) - 1
            while l < r:
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    # skip first duplicates again (watch out for l == r)
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

        return res


        
