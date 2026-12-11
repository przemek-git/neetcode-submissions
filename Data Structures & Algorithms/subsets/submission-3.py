class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        def grow(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            num = nums[i]

            subset.append(nums[i])
            grow(i + 1)

            subset.pop()
            grow(i + 1)

        grow(0)
        return res