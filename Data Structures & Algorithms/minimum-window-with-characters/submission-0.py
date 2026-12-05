class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        mt = Counter(t)
        ms = defaultdict(int)

        l = 0
        shortest = ""
        have, need = 0, len(mt)

        for r in range(len(s)):
            char = s[r]
            ms[char] += 1
            if char in mt and ms[char] == mt[char]:
                have += 1

            while have == need:
                curr_len = r - l + 1
                if not shortest or curr_len < len(shortest):
                    shortest = s[l:r + 1]

                ms[s[l]] -= 1
                if s[l] in mt and ms[s[l]] < mt[s[l]]:
                    have -= 1
                l += 1

        return shortest