class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        
        def get_value(item):
            return item[1]

        sorted_dict = dict(sorted(freq.items(), key=get_value, reverse=True))
        keys = list(sorted_dict.keys())

        res = []
        for i in range(k):
            res.append(keys[i])

        return res
