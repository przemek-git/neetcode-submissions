class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)

        longest = 0

        ic = defaultdict(int)
        ci = defaultdict(int)
        l = 0
        r = 0

        for i in range(len(s)):
            if s[i] not in ci:
                ci[s[i]] = i
                ic[i] = s[i]
                r = i
            else:
                longest = max(longest, r - l + 1)
                prev_idx = ci[s[i]]
                for j in range(l, prev_idx + 1):
                    c = ic.pop(j)
                    ci.pop(c)
                l = prev_idx + 1
                ci[s[i]] = i
                ic[i] = s[i]
                r = i

        longest = max(longest, r - l + 1)
        return longest