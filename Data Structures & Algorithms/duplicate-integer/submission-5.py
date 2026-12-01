class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique = {}
        for num in nums:
            if num in unique:
                unique[num] += 1
                if unique[num] > 1:
                    return True
            else:
                unique[num] = 1
        return False        