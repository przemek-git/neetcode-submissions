class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        ms1 = Counter(s1)
        ms2 = defaultdict(int)

        l = 0

        for r in range(len(s2)):
            ms2[s2[r]] += 1
            if r - l + 1 > len(s1):
                ms2[s2[l]] -= 1
                if ms2[s2[l]] == 0:
                    del ms2[s2[l]]
                l += 1

            if ms1 == ms2:
                return True
    
        return False