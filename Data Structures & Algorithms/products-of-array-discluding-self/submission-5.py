class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        length = len(nums)
        prefix = [1] * length
        suffix = [1] * length
        output = [-31] * length
        # Input: nums = [1,2,3,4]
        # prefix        [1,2,6,24]
        # suffix        [24,24,12,4]
        # Output:       [24,12,8,6]

        prefix[0] = nums[0]
        for i in range(1, length):
            prefix[i] = prefix[i - 1] * nums[i]

        suffix[length - 1] = nums[length - 1]
        for i in range(length - 2, -1, -1):
            suffix[i] = nums[i] * suffix[i + 1]

        output[0] = suffix[1]
        output[length - 1] = prefix[length - 2]
        for i in range(1, length - 1):
            output[i] = prefix[i - 1] * suffix[i + 1]

        return output