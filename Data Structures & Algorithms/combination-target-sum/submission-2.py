class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combs = []
        
        combination = []

        def addNum(i, curSum):
            if curSum == target:
                combs.append(combination[:])
                return
            elif curSum > target or i >= len(nums):
                return

            num = nums[i]
            
            curSum += num
            combination.append(num)
            addNum(i, curSum)
            curSum -= combination.pop()
            addNum(i + 1, curSum)

        addNum(0, 0)

        return combs