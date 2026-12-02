class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)) + ':' + s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        if s == [""]:
            return []
        l = 0
        r = 0
        res = []
        while l != len(s):
            while s[r] != ':':
                r += 1
            slen = int(s[l:r])
            res.append(s[r + 1 : r + slen + 1])
            l = r + slen + 1
            r = l 
        return res