class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def backtrack(i, combination, target):
            if target == 0:
                res.append(combination[:])
                return
            
            if i >= len(nums) or target < 0:
                return

            combination.append(nums[i])
            backtrack(i, combination, target - nums[i])
            combination.pop()
            backtrack(i + 1, combination, target)

        backtrack(0, [], target)
        return res