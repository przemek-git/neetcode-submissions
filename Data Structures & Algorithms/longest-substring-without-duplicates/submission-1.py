class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        charSet = set()

        l, r = 0, 0
        for i in range(len(s)):
            if s[i] not in charSet:
                charSet.add(s[i])
                longest = max(longest, r - l + 1)
                r += 1
            else:
                # ab c de c fg
                # l       r
                while s[l] != s[r]:
                    charSet.remove(s[l])
                    l += 1
                l += 1
                longest = max(longest, r - l + 1)
                r += 1

        return longest 