class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def hashString(string: str) -> set:
            items = {}
            for c in string:
                items[c] = 1 + items.get(c, 0)
            return frozenset(items.items())

        anagrams = {}
        for s in strs:
            hashedStr = hashString(s)
            if hashedStr in anagrams:
                anagrams[hashedStr].append(s)
            else:
                anagrams[hashedStr] = [s]

        return list(anagrams.values())