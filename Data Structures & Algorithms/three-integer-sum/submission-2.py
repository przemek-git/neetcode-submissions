class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []

        for i, val in enumerate(nums):
            if i > 0 and val == nums[i - 1]:
                continue
            
            l, r = i + 1, len(nums) - 1

            while l < r:
                s = val + nums[l] + nums[r]
                if s > 0:
                    r -= 1
                elif s < 0:
                    l += 1
                else:
                    output.append([val, nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return output
