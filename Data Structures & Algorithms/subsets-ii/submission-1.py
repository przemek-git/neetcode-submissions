class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        output = []
        subset = []

        nums.sort()

        def createSubsets(i):
            if i >= len(nums):
                output.append(subset[:])
                return

            subset.append(nums[i])
            createSubsets(i + 1)
            subset.pop()
            curr = nums[i]
            while i < len(nums) and nums[i] == curr:
                i += 1
            createSubsets(i)
            
        createSubsets(0)

        return output