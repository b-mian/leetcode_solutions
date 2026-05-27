class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product, res = 1, []
        for i in range(len(nums)):
            curr = 0 
            while curr < len(nums):
                if curr == i:
                    curr += 1
                if curr < len(nums):
                    product *= nums[curr]
                curr += 1
            res.append(product)
            product = 1
        return res