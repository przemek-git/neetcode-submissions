class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashs = {}
        hasht = {}
        for c in s:
            if c in hashs:
                hashs[c] += 1 
            else:
                hashs[c] = 1
        
        for c in t:
            if c in hasht:
                hasht[c] += 1 
            else:
                hasht[c] = 1

        if len(hashs) != len(hasht):
            return False

        for key, val in hashs.items():
            if key not in hasht:
                return False
            if hasht[key] != val:
                return False
        
        return True 