class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r: 
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid
            
            # right portion of rotated array
            if nums[mid] < nums[0]:
                if nums[mid] < target and target <= nums[-1]:
                    l = mid + 1
                else:
                    r = mid - 1
            # left portion of rotated array
            else:
                if nums[mid] > target and nums[0] <= target:
                    r = mid - 1
                else:
                    l = mid + 1
        return -1