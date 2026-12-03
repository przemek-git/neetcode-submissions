class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        numsSet = set(nums)

        longest, current = 0, 0

        for num in numsSet:
            if num - 1 not in numsSet:
                current = 1
                currentNum = num
                while currentNum + 1 in numsSet:
                    current += 1
                    currentNum += 1
                longest = max(longest, current)

        return longest 