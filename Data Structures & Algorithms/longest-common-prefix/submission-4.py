class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for c in range(len(strs[0])):
            for s in range(len(strs)):
                if len(strs[s]) == c or strs[s][c] != strs[0][c]:
                    return strs[s][:c]
        return strs[0]