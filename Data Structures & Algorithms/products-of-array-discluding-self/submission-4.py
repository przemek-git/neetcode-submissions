class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        output = [1] * l 
        output[1] = nums[0]
        for i in range(2, l):
            output[i] = nums[i - 1] * output[i - 1]

        r_product = 1
        for i in range(l - 1, -1, -1):
            output[i] = output[i] * r_product
            r_product = nums[i] * r_product

        return output