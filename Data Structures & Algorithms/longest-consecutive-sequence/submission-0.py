class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        current, longest = 0, 0

        nums.sort()

        for i in range(len(nums)):
            if i == 0:
                current = 1
            elif nums[i] == nums[i - 1] + 1:
                current += 1
            elif nums[i] == nums[i - 1]:
                continue
            else:
                longest = max(current, longest)
                current = 1
        
        longest = max(current, longest)

        return longest

