class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zeroes = 0
        
        for i in range(len(nums)):
            if nums[i] == 0:
                zeroes += 1
            else:
                product *= nums[i]
        
        output = []

        for i in range(len(nums)):
            if zeroes > 1:
                output.append(0)
            elif zeroes == 1 and nums[i] != 0:
                output.append(0)
            elif nums[i] == 0:
                output.append(product)
            else:
                output.append(product // nums[i])

        return output                
            