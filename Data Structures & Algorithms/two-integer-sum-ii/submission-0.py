class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start, end = 0, len(numbers) - 1

        while start < end:
            cur = numbers[start] + numbers[end]
            
            if cur == target:
                return [start + 1, end + 1]
            
            if cur < target:
                start += 1
            else:
                end -= 1