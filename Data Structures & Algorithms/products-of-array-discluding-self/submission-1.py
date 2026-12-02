class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)

        prefix, postfix, output = [1] * length, [1] * length, [1] * length

        prefix[0] = nums[0]
        for i in range(1, length):
            prefix[i] = prefix[i - 1] * nums[i]
                
        postfix[length - 1] = nums[length - 1]
        for i in range(length - 2, -1, -1):
            postfix[i] = nums[i] * postfix[i + 1]

        for i in range(length):
            if i == 0:
                output[i] = postfix[i + 1]
            elif i < length - 1:
                output[i] = prefix[i - 1] * postfix[i + 1]
            else:
                output[i] = prefix[i - 1]

        return output